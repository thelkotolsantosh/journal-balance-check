import io
import unittest
from journals import audit, money

HEADER = "journal,line,account,debit,credit\n"


class JournalsTests(unittest.TestCase):
    def test_separate_journals(self):
        result = audit(io.StringIO(HEADER + "A,1,X,0,1\n" + "B,1,X,1,\n"))
        self.assertEqual(result, {"A": [0, 100], "B": [100, 0]})

    def test_precision(self):
        rows = "A,1,X,0.1,\nA,2,Y,0.2,\nA,3,Z,,0.30"
        self.assertEqual(audit(io.StringIO(HEADER + rows)), {"A": [30, 30]})
        self.assertEqual(money(-5), "-0.05")

    def test_invalid_input(self):
        for row in ("", "A,1,X,1,1", "A,1,X,0,0", "A,1,X,1.234,", "A,1,,1,", "A,1,X,-1,"):
            with self.subTest(row=row), self.assertRaises(ValueError):
                audit(io.StringIO(HEADER + row))

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            audit(io.StringIO(HEADER + "A,1,X,1,\n" * 2))
