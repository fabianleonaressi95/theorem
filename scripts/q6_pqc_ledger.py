"""Experimental Q6 ledger core with pluggable post-quantum signatures.

This module deliberately does not implement cryptography or consensus. Production
callers must inject a vetted ML-DSA implementation and a distributed BFT layer.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from typing import Any, Callable, Mapping, Protocol


class Signer(Protocol):
    key_id: str
    def sign(self, message: bytes) -> bytes: ...


Verifier = Callable[[str, bytes, bytes], bool]
GeometryVerifier = Callable[[str], bool]


def canonical_json(value: Any) -> bytes:
    """Stable UTF-8 JSON encoding for hash/signature inputs."""
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def q6_vertex(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value < 64:
        raise ValueError("Q6 vertices must be integers in [0, 63]")
    return value


def q6_edge(source: int, target: int) -> tuple[int, int]:
    """Return a canonical undirected Q6 edge; endpoints differ in one bit."""
    source, target = q6_vertex(source), q6_vertex(target)
    if (source ^ target).bit_count() != 1:
        raise ValueError("Q6 edge endpoints must differ in exactly one bit")
    return (min(source, target), max(source, target))


@dataclass(frozen=True)
class SignedTransaction:
    source: int
    target: int
    payload: Mapping[str, Any]
    key_id: str
    signature: str

    def unsigned(self) -> dict[str, Any]:
        q6_edge(self.source, self.target)  # validate adjacency without erasing orientation
        return {"source": self.source, "target": self.target, "payload": dict(self.payload)}

    def signing_bytes(self) -> bytes:
        return canonical_json(self.unsigned())

    def as_dict(self) -> dict[str, Any]:
        return {**self.unsigned(), "key_id": self.key_id, "signature": self.signature}

    @property
    def txid(self) -> str:
        return digest(b"Q6TX\x00" + canonical_json(self.as_dict()))


def merkle_root(leaves: list[str]) -> str:
    """Domain-separated binary Merkle root; duplicate the final odd leaf."""
    if not leaves:
        return digest(b"Q6EMPTY\x00")
    level = [hashlib.sha256(b"Q6LEAF\x00" + bytes.fromhex(x)).digest()
             for x in leaves]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(b"Q6NODE\x00" + level[i] + level[i + 1]).digest()
                 for i in range(0, len(level), 2)]
    return level[0].hex()


@dataclass(frozen=True)
class Block:
    height: int
    previous_hash: str
    transaction_ids: tuple[str, ...]
    transactions: tuple[SignedTransaction, ...]
    merkle_root: str
    block_hash: str
    geometry_commitment: str | None = None

    def header(self) -> dict[str, Any]:
        return {
            "height": self.height,
            "previous_hash": self.previous_hash,
            "transaction_ids": list(self.transaction_ids),
            "merkle_root": self.merkle_root,
            "geometry_commitment": self.geometry_commitment,
        }


class Q6Ledger:
    """Single-process reference ledger; not a distributed blockchain."""

    def __init__(self) -> None:
        self.blocks: list[Block] = []

    def append(self, source: int, target: int, payload: Mapping[str, Any],
               signer: Signer, geometry_certificate: object | None = None) -> Block:
        q6_edge(source, target)  # validate adjacency; preserve directed event orientation
        unsigned = {"source": source, "target": target, "payload": dict(payload)}
        message = canonical_json(unsigned)
        tx = SignedTransaction(source, target, dict(payload), signer.key_id,
                               signer.sign(message).hex())
        txid = tx.txid
        previous = self.blocks[-1].block_hash if self.blocks else "0" * 64
        height = len(self.blocks)
        root = merkle_root([txid])
        geometry_commitment = None
        if geometry_certificate is not None:
            # Import lazily: ordinary ledger-only users do not need NumPy.
            from scripts.q6_geometry_audit import verify_q6_geometry_certificate
            if not verify_q6_geometry_certificate(geometry_certificate):
                raise ValueError("invalid Q6 Cartan geometry certificate")
            geometry_commitment = geometry_certificate.commitment
        header = {"height": height, "previous_hash": previous,
                  "transaction_ids": [txid], "merkle_root": root,
                  "geometry_commitment": geometry_commitment}
        block_hash = digest(b"Q6BLOCK\x00" + canonical_json(header))
        block = Block(height, previous, (txid,), (tx,), root, block_hash,
                      geometry_commitment)
        self.blocks.append(block)
        return block

    def verify(self, verifier: Verifier,
               geometry_verifier: GeometryVerifier | None = None) -> bool:
        previous = "0" * 64
        for height, block in enumerate(self.blocks):
            if block.height != height or block.previous_hash != previous:
                return False
            txids = tuple(tx.txid for tx in block.transactions)
            if txids != block.transaction_ids or merkle_root(list(txids)) != block.merkle_root:
                return False
            if block.geometry_commitment is not None:
                if geometry_verifier is None or not geometry_verifier(block.geometry_commitment):
                    return False
            for tx in block.transactions:
                try:
                    tx.unsigned()
                    signature = bytes.fromhex(tx.signature)
                    if not verifier(tx.key_id, tx.signing_bytes(), signature):
                        return False
                except (ValueError, TypeError):
                    return False
            expected = digest(b"Q6BLOCK\x00" + canonical_json(block.header()))
            if expected != block.block_hash:
                return False
            previous = block.block_hash
        return True
