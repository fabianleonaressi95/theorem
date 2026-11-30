import hashlib
import unittest

from scripts.q6_pqc_ledger import Q6Ledger, canonical_json, merkle_root, q6_edge


class TestOnlySigner:
    """Deterministic test double; emphatically NOT a cryptographic signature."""
    key_id = "test-key"
    secret = b"unit-test-only"

    def sign(self, message: bytes) -> bytes:
        return hashlib.sha256(self.secret + message).digest()


def test_only_verify(key_id: str, message: bytes, signature: bytes) -> bool:
    return key_id == "test-key" and signature == hashlib.sha256(
        TestOnlySigner.secret + message
    ).digest()


class LedgerTests(unittest.TestCase):
    def test_q6_edge_is_single_bit_and_canonical(self):
        self.assertEqual(q6_edge(3, 2), (2, 3))
        with self.assertRaises(ValueError):
            q6_edge(0, 3)

    def test_canonical_json_is_order_independent(self):
        self.assertEqual(canonical_json({"b": 2, "a": 1}),
                         canonical_json({"a": 1, "b": 2}))

    def test_merkle_empty_and_odd_leaf(self):
        self.assertEqual(merkle_root([]), hashlib.sha256(b"Q6EMPTY\x00").hexdigest())
        leaves = [hashlib.sha256(bytes([i])).hexdigest() for i in range(3)]
        self.assertEqual(merkle_root(leaves), merkle_root(list(leaves)))
        self.assertNotEqual(merkle_root(leaves), merkle_root(leaves[:2]))

    def test_append_and_verify_chain(self):
        ledger = Q6Ledger()
        signer = TestOnlySigner()
        first = ledger.append(0, 1, {"kind": "transfer", "amount": 7}, signer)
        second = ledger.append(1, 3, {"kind": "state", "value": "ok"}, signer)
        self.assertEqual(first.height, 0)
        self.assertEqual(second.height, 1)
        self.assertEqual(second.previous_hash, first.block_hash)
        self.assertEqual(first.transactions[0].source, 0)
        self.assertEqual(first.transactions[0].target, 1)
        reverse = ledger.append(1, 0, {"kind": "reverse"}, signer)
        self.assertEqual(reverse.transactions[0].source, 1)
        self.assertEqual(reverse.transactions[0].target, 0)
        self.assertTrue(ledger.verify(test_only_verify))

    def test_rejects_non_q6_transition(self):
        with self.assertRaises(ValueError):
            Q6Ledger().append(0, 7, {"kind": "bad"}, TestOnlySigner())

    def test_detects_payload_tampering(self):
        ledger = Q6Ledger()
        ledger.append(0, 1, {"amount": 7}, TestOnlySigner())
        block = ledger.blocks[0]
        tx = block.transactions[0]
        object.__setattr__(tx, "payload", {"amount": 8})
        self.assertFalse(ledger.verify(test_only_verify))

    def test_geometry_commitment_is_bound_into_block_hash_and_validator_vote(self):
        from scripts.q6_geometry_audit import build_q6_geometry_certificate
        ledger = Q6Ledger()
        cert = build_q6_geometry_certificate()
        block = ledger.append(
            0, 1, {"kind": "cartan-certified"}, TestOnlySigner(),
            geometry_certificate=cert,
        )
        self.assertEqual(block.geometry_commitment, cert.commitment)
        self.assertEqual(block.header()["geometry_commitment"], cert.commitment)
        legacy = Q6Ledger().append(
            0, 1, {"kind": "cartan-certified"}, TestOnlySigner()
        )
        self.assertNotEqual(block.block_hash, legacy.block_hash)
        self.assertTrue(ledger.verify(
            test_only_verify, geometry_verifier=lambda root: root == cert.commitment
        ))
        self.assertFalse(ledger.verify(test_only_verify))
        object.__setattr__(block, "geometry_commitment", "0" * 64)
        self.assertFalse(ledger.verify(
            test_only_verify, geometry_verifier=lambda root: root == cert.commitment
        ))

    def test_ledger_rejects_forged_geometry_certificate(self):
        from dataclasses import replace
        from scripts.q6_geometry_audit import build_q6_geometry_certificate
        cert = build_q6_geometry_certificate()
        forged = replace(cert, commitment="0" * 64)
        with self.assertRaisesRegex(ValueError, "geometry certificate"):
            Q6Ledger().append(
                0, 1, {"kind": "forged"}, TestOnlySigner(),
                geometry_certificate=forged,
            )


if __name__ == "__main__":
    unittest.main()
