import unittest
from pathlib import Path

from tools.list_demos import discover


class ListDemosTest(unittest.TestCase):
    def test_discovers_repository_demos(self):
        root = Path(__file__).resolve().parents[1]
        demos = discover(root)

        self.assertGreaterEqual(len(demos), 3)
        self.assertTrue(all(item["command"].startswith("python demo/") for item in demos))


if __name__ == "__main__":
    unittest.main()
