"""Offline purchase reconciliation on synthetic, independently keyed receipts."""
from collections import Counter, defaultdict
from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class Capture:
    receipt: str  # Known from controlled test; not inferred from transaction ID.
    transaction_id: str | None
    value_minor: int = 1500
    currency: str = "USD"


def audit(eligible_orders, captures):
    """Inputs already scoped to one property, matured cohort and consent rule."""
    if any(not tx or not tx.strip() for tx in eligible_orders.values()):
        raise ValueError("The order-to-ID mapping must be nonempty")
    if len(set(eligible_orders.values())) != len(eligible_orders):
        raise ValueError("The intended mapping must be unique")
    missing_ids = set()
    receipts_by_id = defaultdict(set)
    payloads_by_pair = defaultdict(set)
    pairs = Counter()
    for row in captures:
        if not row.transaction_id or not row.transaction_id.strip():
            missing_ids.add(row.receipt)
            continue
        tx = row.transaction_id   # Preserve exact ID.
        pair = row.receipt, tx
        receipts_by_id[tx].add(row.receipt)
        pairs[pair] += 1
        payloads_by_pair[pair].add((row.currency, row.value_minor))
    expected = set(eligible_orders.items())
    observed = set(pairs)
    return {
        "unmatched_orders": expected - observed,
        "unmatched_captures": observed - expected,
        "invalid_id_receipts": missing_ids,
        "repeated_pairs": {p for p, n in pairs.items() if n > 1},
        "collisions": {tx for tx, receipts in receipts_by_id.items() if len(receipts) > 1},
        "conflicting_payloads": {p for p, payloads in payloads_by_pair.items() if len(payloads) > 1},
    }


class ReconciliationCases(unittest.TestCase):
    def setUp(self):
        self.orders = {"north/001": "north:001", "south/001": "south:001"}
        self.a, self.b = (Capture(r, tx) for r, tx in self.orders.items())

    def test_equal_counts_hide_missing_purchase(self):
        rows = [self.a, self.a]
        self.assertEqual(len(self.orders), len(rows))  # Naive baseline passes.
        result = audit(self.orders, rows)
        self.assertEqual({("south/001", "south:001")}, result["unmatched_orders"])
        self.assertEqual({("north/001", "north:001")}, result["repeated_pairs"])
        self.assertEqual(set(), result["collisions"])

    def test_corrected_capture(self):
        self.assertTrue(all(not findings for findings in audit(self.orders, [self.a, self.b]).values()))

    def test_cross_order_collision_is_not_a_repeat(self):
        wrong = Capture("south/001", "north:001")
        result = audit(self.orders, [self.a, wrong])
        self.assertEqual({"north:001"}, result["collisions"])
        self.assertEqual(set(), result["repeated_pairs"])
        self.assertEqual({("south/001", "north:001")}, result["unmatched_captures"])

    def test_collector_uses_different_id_for_same_order(self):
        other = Capture("north/001", "collector:north:001")
        result = audit(self.orders, [self.a, self.b, other])
        self.assertEqual({("north/001", "collector:north:001")}, result["unmatched_captures"])
        self.assertEqual(set(), result["unmatched_orders"])
        self.assertEqual(set(), result["collisions"])

    def test_empty_id_is_not_normalized_into_match(self):
        for invalid in (None, "", " "):
            with self.subTest(invalid=invalid):
                result = audit(self.orders, [self.a, Capture("south/001", invalid)])
                self.assertEqual({"south/001"}, result["invalid_id_receipts"])
                self.assertEqual({("south/001", "south:001")}, result["unmatched_orders"])

    def test_value_change_is_not_a_second_order(self):
        result = audit(self.orders, [self.a, self.b, Capture("south/001", "south:001", 1600)])
        self.assertEqual({("south/001", "south:001")}, result["conflicting_payloads"])
        self.assertEqual(set(), result["unmatched_orders"])

    def test_currency_mismatch_is_visible(self):
        result = audit(self.orders, [self.a, self.b, Capture("south/001", "south:001", currency="EUR")])
        self.assertEqual({("south/001", "south:001")}, result["conflicting_payloads"])

    def test_extra_capture_not_assumed_to_be_paid(self):
        result = audit(self.orders, [self.a, self.b, Capture("test/999", "test:999")])
        self.assertEqual({("test/999", "test:999")}, result["unmatched_captures"])

    def test_preserve_case_and_leading_zeros(self):
        for wrong in ("NORTH:001", "north:1"):
            result = audit(self.orders, [Capture("north/001", wrong), self.b])
            self.assertEqual({("north/001", "north:001")}, result["unmatched_orders"])

    def test_reject_invalid_intended_mapping(self):
        for invalid in ({"a": "same", "b": "same"}, {"a": ""}):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                audit(invalid, [])


if __name__ == "__main__":
    unittest.main()
