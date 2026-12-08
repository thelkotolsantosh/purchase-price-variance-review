import io
import sqlite3
import unittest

from review import review


def run(rows, orders="A,100\n"):
    return review(io.StringIO("po_line,unit_minor\n" + orders),
                  io.StringIO("invoice_line,po_line,quantity,unit_minor\n" + rows))


class ReviewTests(unittest.TestCase):
    def test_signed(self):
        result = run("X,A,3,120\nY,A,2,90\n")
        self.assertEqual([e["variance_minor"] for e in result["exceptions"]], [60, -20])
        self.assertEqual(result["net_known_variance_minor"], 40)

    def test_unknown(self):
        self.assertIsNone(run("X,B,1,100\n")["exceptions"][0]["variance_minor"])

    def test_match(self):
        self.assertEqual(run("X,A,3,100\n")["matched"], 1)

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            run("X,A,3,100\nX,A,3,100\n")

    def test_zero_quantity(self):
        with self.assertRaises(sqlite3.IntegrityError):
            run("X,A,0,100\n")

    def test_decimal(self):
        with self.assertRaises(ValueError):
            run("X,A,2,1.50\n")
