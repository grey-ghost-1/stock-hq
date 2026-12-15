import unittest
from periods import ttm

class Periods(unittest.TestCase):
    def test_continuity(self):
        rows = [dict(start="2025-"+a, end="2025-"+b, val=5) for a,b in
                [("10-01","12-31"),("07-01","09-30"),("04-01","06-30"),("01-01","03-31")]]
        self.assertEqual(ttm(rows),20)
        self.assertIsNone(ttm(rows[:3]))
        rows[0]["start"]="2025-10-02"
        self.assertIsNone(ttm(rows))

if __name__ == "__main__":
    unittest.main()
