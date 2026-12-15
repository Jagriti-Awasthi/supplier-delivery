import unittest
from analyse import calculate


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.orders = {r["po_id"]: r for r in calculate()}

    def test_early_and_split(self):
        self.assertEqual(self.orders["PO101"]["otif"], 1)
        self.assertEqual(self.orders["PO103"]["by_due"], 40)
        self.assertEqual(self.orders["PO103"]["otif"], 1)

    def test_partial(self):
        row = self.orders["PO112"]
        self.assertEqual((row["by_due"], row["on_time"], row["otif"]), (20, 1, 0))

    def test_undated_and_missing(self):
        self.assertEqual(self.orders["PO131"]["by_due"], 0)
        self.assertEqual(self.orders["PO148"]["by_due"], 0)

    def test_five_suppliers(self):
        expected = {"Arun Paper": (11, 10), "Banyan Tools": (12, 8),
                    "Cedar Packs": (9, 8), "Delta Cables": (8, 7), "Elm Parts": (7, 5)}
        self.assertEqual(len(self.orders), 60)
        for name, counts in expected.items():
            group = [r for r in self.orders.values() if r["supplier"] == name]
            self.assertEqual(len(group), 12)
            self.assertEqual(tuple(sum(r[k] for r in group) for k in ("on_time", "otif")), counts)
