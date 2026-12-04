# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Order lookup. Run:  python3 -m unittest -v   (standard library only)"""
import unittest

from shop import find_orders, make_database


class FindOrders(unittest.TestCase):
    def setUp(self) -> None:
        self.conn = make_database()

    def test_a_customer_sees_their_own_orders(self) -> None:
        items = [order["item"] for order in find_orders(self.conn, "ana@example.com")]
        self.assertEqual(items, ["Linen shirt", "Canvas tote"])

    def test_a_customer_with_one_order(self) -> None:
        self.assertEqual(len(find_orders(self.conn, "ben@example.com")), 1)

    def test_an_unknown_email_has_no_orders(self) -> None:
        self.assertEqual(find_orders(self.conn, "nobody@example.com"), [])

    def test_an_injected_email_cannot_return_other_orders(self) -> None:
        self.assertEqual(find_orders(self.conn, "' OR '1'='1"), [])


if __name__ == "__main__":
    unittest.main()
