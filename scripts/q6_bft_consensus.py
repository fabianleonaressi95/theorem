"""Small, auditable PBFT-style quorum-certificate core.

This is NOT a complete PBFT implementation: leader election, networking,
timeouts, view-change, state transfer and durable replica storage are absent.
Signatures are supplied by an external vetted implementation.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable, Literal, Protocol

Phase = Literal["PREPARE", "COMMIT"]
Verifier = Callable[[str, bytes, bytes], bool]


class VoteSigner(Protocol):
    key_id: str
    def sign(self, message: bytes) -> bytes: ...


class BFTError(ValueError):
    """Invalid consensus configuration, vote, or quorum certificate."""


class EquivocationError(BFTError):
    """A validator attempted conflicting votes in one height/view/phase."""


@dataclass(frozen=True)
class BFTConfig:
    chain_id: str
    validator_ids: tuple[str, ...]
    f: int = 1
    require_geometry_certificate: bool = True

    def __post_init__(self) -> None:
        if not self.chain_id:
            raise BFTError("chain_id must be non-empty")
        if self.f < 0:
            raise BFTError("f must be non-negative")
        if len(set(self.validator_ids)) != len(self.validator_ids):
            raise BFTError("validator IDs must be unique")
        if len(self.validator_ids) != 3 * self.f + 1:
            raise BFTError("v0 requires exactly n = 3f + 1 validators")
        if any(not item for item in self.validator_ids):
            raise BFTError("validator IDs must be non-empty")

    @property
    def quorum_size(self) -> int:
        return 2 * self.f + 1


@dataclass(frozen=True)
class Vote:
    chain_id: str
    height: int
    view: int
    phase: Phase
    block_hash: str
    validator_id: str
    signature: str

    def unsigned(self) -> dict[str, object]:
        return {
            "domain": "Q6BFT-VOTE-v1",
            "chain_id": self.chain_id,
            "height": self.height,
            "view": self.view,
            "phase": self.phase,
            "block_hash": self.block_hash,
            "validator_id": self.validator_id,
        }

    def signing_bytes(self) -> bytes:
        # Local import avoids coupling the BFT core to ledger state.
        import json
        return json.dumps(
            self.unsigned(), sort_keys=True, separators=(",", ":"),
            ensure_ascii=False, allow_nan=False,
        ).encode("utf-8")


@dataclass(frozen=True)
class QuorumCertificate:
    chain_id: str
    height: int
    view: int
    phase: Phase
    block_hash: str
    votes: tuple[Vote, ...]


def make_vote(config: BFTConfig, height: int, view: int, phase: Phase,
              block_hash: str, signer: VoteSigner) -> Vote:
    if height < 0 or view < 0:
        raise BFTError("height and view must be non-negative")
    if phase not in ("PREPARE", "COMMIT"):
        raise BFTError("unknown vote phase")
    if signer.key_id not in config.validator_ids:
        raise BFTError("signer is not a configured validator")
    if len(block_hash) != 64:
        raise BFTError("block_hash must be a 32-byte hexadecimal digest")
    try:
        bytes.fromhex(block_hash)
    except ValueError as exc:
        raise BFTError("block_hash must be hexadecimal") from exc
    unsigned = Vote(config.chain_id, height, view, phase, block_hash,
                    signer.key_id, "")
    return Vote(config.chain_id, height, view, phase, block_hash,
                signer.key_id, signer.sign(unsigned.signing_bytes()).hex())


def verify_vote(vote: Vote, config: BFTConfig, verifier: Verifier) -> bool:
    if vote.chain_id != config.chain_id:
        return False
    if vote.validator_id not in config.validator_ids:
        return False
    if vote.height < 0 or vote.view < 0 or vote.phase not in ("PREPARE", "COMMIT"):
        return False
    if len(vote.block_hash) != 64:
        return False
    try:
        bytes.fromhex(vote.block_hash)
        signature = bytes.fromhex(vote.signature)
        return verifier(vote.validator_id, vote.signing_bytes(), signature)
    except (ValueError, TypeError):
        return False


def build_quorum_certificate(votes: Iterable[Vote], config: BFTConfig,
                             verifier: Verifier) -> QuorumCertificate:
    items = tuple(votes)
    if not items:
        raise BFTError("empty vote set")
    first = items[0]
    seen: set[str] = set()
    for vote in items:
        if (vote.chain_id, vote.height, vote.view, vote.phase, vote.block_hash) != (
            first.chain_id, first.height, first.view, first.phase, first.block_hash
        ):
            raise BFTError("votes do not certify the same statement")
        if vote.validator_id in seen:
            raise BFTError("duplicate validator in quorum")
        if not verify_vote(vote, config, verifier):
            raise BFTError("invalid or unauthorized vote")
        seen.add(vote.validator_id)
    if len(seen) < config.quorum_size:
        raise BFTError(
            f"insufficient quorum: need {config.quorum_size}, got {len(seen)}"
        )
    return QuorumCertificate(first.chain_id, first.height, first.view,
                             first.phase, first.block_hash, items)


@dataclass
class VoteBook:
    """Replica-local anti-equivocation guard; persist this state in production."""
    _seen: dict[tuple[int, int, Phase, str], str] = field(default_factory=dict)

    def record(self, vote: Vote) -> None:
        slot = (vote.height, vote.view, vote.phase, vote.validator_id)
        previous = self._seen.get(slot)
        if previous is not None and previous != vote.block_hash:
            raise EquivocationError(
                f"validator {vote.validator_id} equivocated in {vote.phase}"
            )
        if previous is not None:
            raise BFTError("duplicate vote")
        self._seen[slot] = vote.block_hash


@dataclass
class BFTCoordinator:
    """Deterministic single-process collector for one height/view."""
    config: BFTConfig
    height: int
    view: int = 0
    vote_book: VoteBook = field(default_factory=VoteBook)
    prepare_votes: dict[str, Vote] = field(default_factory=dict)
    commit_votes: dict[str, Vote] = field(default_factory=dict)
    prepared_block_hash: str | None = None

    def _accept_prepare(self, vote: Vote, verifier: Verifier) -> QuorumCertificate | None:
        if (vote.height, vote.view, vote.phase) != (self.height, self.view, "PREPARE"):
            raise BFTError("vote does not belong to this PREPARE round")
        if not verify_vote(vote, self.config, verifier):
            raise BFTError("invalid PREPARE vote")
        self.vote_book.record(vote)
        self.prepare_votes[vote.validator_id] = vote
        if len(self.prepare_votes) >= self.config.quorum_size:
            qc = build_quorum_certificate(self.prepare_votes.values(),
                                           self.config, verifier)
            self.prepared_block_hash = qc.block_hash
            return qc
        return None

    def add_prepare(self, vote: Vote, verifier: Verifier) -> QuorumCertificate | None:
        if self.config.require_geometry_certificate:
            raise BFTError("certified PREPARE required by secure BFT configuration")
        return self._accept_prepare(vote, verifier)

    def add_prepare_certified(self, vote: Vote, block: object,
                              verifier: Verifier,
                              geometry_verifier: Callable[[str], bool]
                              ) -> QuorumCertificate | None:
        """Accept PREPARE only for a hash-bound, independently verified Cartan block.

        Every production replica must call this gate before signing/counting
        PREPARE. The ordinary add_prepare method remains for legacy experiments.
        """
        from scripts.q6_pqc_ledger import canonical_json, digest

        commitment = getattr(block, "geometry_commitment", None)
        block_hash = getattr(block, "block_hash", None)
        header_method = getattr(block, "header", None)
        if not commitment or not callable(header_method):
            raise BFTError("PREPARE requires a certificate-bearing Q6 block")
        if not geometry_verifier(commitment):
            raise BFTError("Q6 Cartan geometry certificate rejected")
        expected_hash = digest(b"Q6BLOCK\x00" + canonical_json(header_method()))
        if expected_hash != block_hash:
            raise BFTError("block header/hash mismatch")
        if vote.block_hash != block_hash:
            raise BFTError("PREPARE vote does not bind the certified block")
        return self._accept_prepare(vote, verifier)

    def add_commit(self, vote: Vote, verifier: Verifier) -> QuorumCertificate | None:
        if self.prepared_block_hash is None:
            raise BFTError("cannot COMMIT before a valid PREPARE quorum")
        if (vote.height, vote.view, vote.phase) != (self.height, self.view, "COMMIT"):
            raise BFTError("vote does not belong to this COMMIT round")
        if vote.block_hash != self.prepared_block_hash:
            raise BFTError("COMMIT block differs from prepared block")
        if not verify_vote(vote, self.config, verifier):
            raise BFTError("invalid COMMIT vote")
        self.vote_book.record(vote)
        self.commit_votes[vote.validator_id] = vote
        if len(self.commit_votes) >= self.config.quorum_size:
            return build_quorum_certificate(self.commit_votes.values(),
                                            self.config, verifier)
        return None

    def finalized(self, commit_qc: QuorumCertificate, verifier: Verifier) -> bool:
        if self.prepared_block_hash is None:
            return False
        if (commit_qc.chain_id, commit_qc.height, commit_qc.view,
            commit_qc.phase, commit_qc.block_hash) != (
            self.config.chain_id, self.height, self.view, "COMMIT",
            self.prepared_block_hash
        ):
            return False
        try:
            checked = build_quorum_certificate(commit_qc.votes,
                                                self.config, verifier)
        except BFTError:
            return False
        return checked == commit_qc
