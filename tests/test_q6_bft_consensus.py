import hashlib
import unittest

from scripts.q6_bft_consensus import (
    BFTConfig, BFTCoordinator, BFTError, EquivocationError, VoteBook,
    build_quorum_certificate, make_vote,
)


class TestOnlyValidator:
    """Test double only; not a cryptographic signature implementation."""
    def __init__(self, key_id):
        self.key_id = key_id

    def sign(self, message):
        return hashlib.sha256((self.key_id + "|test-only|").encode() + message).digest()


def test_verifier(key_id, message, signature):
    return signature == hashlib.sha256(
        (key_id + "|test-only|").encode() + message
    ).digest()


def config():
    return BFTConfig("q6-testnet", ("v0", "v1", "v2", "v3"), f=1, require_geometry_certificate=False)


def vote(validator, phase, block_hash="a" * 64):
    return make_vote(config(), 0, 0, phase, block_hash,
                     TestOnlyValidator(validator))


class BFTTests(unittest.TestCase):
    def test_four_validators_require_three_votes(self):
        cfg = config()
        votes = [vote(v, "PREPARE") for v in ("v0", "v1")]
        with self.assertRaisesRegex(BFTError, "insufficient quorum"):
            build_quorum_certificate(votes, cfg, test_verifier)
        qc = build_quorum_certificate(
            votes + [vote("v2", "PREPARE")], cfg, test_verifier
        )
        self.assertEqual(len(qc.votes), 3)
        self.assertEqual(cfg.quorum_size, 3)

    def test_duplicate_and_nonmember_votes_rejected(self):
        cfg = config()
        with self.assertRaisesRegex(BFTError, "duplicate validator"):
            build_quorum_certificate(
                [vote("v0", "PREPARE"), vote("v0", "PREPARE"),
                 vote("v1", "PREPARE")], cfg, test_verifier
            )
        with self.assertRaisesRegex(BFTError, "not a configured validator"):
            make_vote(cfg, 0, 0, "PREPARE", "a" * 64,
                      TestOnlyValidator("outsider"))

    def test_invalid_signature_rejected(self):
        cfg = config()
        bad = make_vote(cfg, 0, 0, "PREPARE", "a" * 64,
                        TestOnlyValidator("v0"))
        from dataclasses import replace
        bad = replace(bad, signature="00" * 32)
        with self.assertRaisesRegex(BFTError, "invalid"):
            build_quorum_certificate(
                [bad, vote("v1", "PREPARE"), vote("v2", "PREPARE")],
                cfg, test_verifier
            )

    def test_vote_book_detects_equivocation(self):
        book = VoteBook()
        book.record(vote("v0", "PREPARE", "a" * 64))
        with self.assertRaises(EquivocationError):
            book.record(vote("v0", "PREPARE", "b" * 64))
        with self.assertRaisesRegex(BFTError, "duplicate vote"):
            book.record(vote("v0", "PREPARE", "a" * 64))

    def test_prepare_then_commit_finalizes_same_block(self):
        cfg = config()
        node = BFTCoordinator(cfg, height=0, view=0)
        prepare_qc = None
        for validator in ("v0", "v1", "v2"):
            prepare_qc = node.add_prepare(vote(validator, "PREPARE"), test_verifier)
        self.assertIsNotNone(prepare_qc)
        self.assertEqual(prepare_qc.phase, "PREPARE")
        commit_qc = None
        for validator in ("v0", "v1", "v2"):
            commit_qc = node.add_commit(vote(validator, "COMMIT"), test_verifier)
        self.assertIsNotNone(commit_qc)
        self.assertTrue(node.finalized(commit_qc, test_verifier))

    def test_commit_without_prepare_and_conflicting_commit_rejected(self):
        cfg = config()
        node = BFTCoordinator(cfg, height=0, view=0)
        with self.assertRaisesRegex(BFTError, "before"):
            node.add_commit(vote("v0", "COMMIT"), test_verifier)
        for validator in ("v0", "v1", "v2"):
            node.add_prepare(vote(validator, "PREPARE"), test_verifier)
        with self.assertRaisesRegex(BFTError, "differs"):
            node.add_commit(vote("v3", "COMMIT", "b" * 64), test_verifier)

    def test_config_requires_exact_three_f_plus_one(self):
        with self.assertRaisesRegex(BFTError, "3f"):
            BFTConfig("bad", ("v0", "v1", "v2"), f=1)

    def test_prepare_requires_independently_verified_cartan_block(self):
        from scripts.q6_geometry_audit import build_q6_geometry_certificate
        from scripts.q6_pqc_ledger import Q6Ledger
        cert = build_q6_geometry_certificate()
        class TestLedgerSigner:
            key_id = "ledger-test"
            def sign(self, message):
                return hashlib.sha256(b"ledger-test|" + message).digest()
        block = Q6Ledger().append(
            0, 1, {"kind": "cartan"}, TestLedgerSigner(),
            geometry_certificate=cert,
        )
        secure_config = BFTConfig(
            "q6-testnet", ("v0", "v1", "v2", "v3"), f=1,
            require_geometry_certificate=True,
        )
        node = BFTCoordinator(secure_config, height=0, view=0)
        signed_vote = make_vote(
            config(), 0, 0, "PREPARE", block.block_hash,
            TestOnlyValidator("v0"),
        )
        with self.assertRaisesRegex(BFTError, "certified PREPARE required"):
            node.add_prepare(signed_vote, test_verifier)
        with self.assertRaisesRegex(BFTError, "certificate rejected"):
            node.add_prepare_certified(
                signed_vote, block, test_verifier, lambda _root: False
            )
        with self.assertRaisesRegex(BFTError, "requires a certificate"):
            node.add_prepare_certified(
                signed_vote, object(), test_verifier, lambda _root: True
            )
        result = node.add_prepare_certified(
            signed_vote, block, test_verifier,
            lambda root: root == cert.commitment,
        )
        self.assertIsNone(result)
        self.assertEqual(len(node.prepare_votes), 1)


if __name__ == "__main__":
    unittest.main()
