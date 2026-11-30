import unittest

from harness import check_items, load_class, load_policy, load_store, run_negotiation


class LoaderTests(unittest.TestCase):
    def test_absolute_windows_path_loads_seller(self):
        from pathlib import Path

        seller = load_class(str(Path(__file__).with_name("example_seller.py").resolve()), "Seller")
        self.assertEqual(seller.__name__, "Seller")


if __name__ == "__main__":
    unittest.main()
