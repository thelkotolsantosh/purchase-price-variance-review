"""Review billed unit prices against approved procurement snapshots."""
import argparse
import csv
import json
import sqlite3
from contextlib import closing
from pathlib import Path


def read_rows(stream, columns, text_count):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != columns.split(","):
        raise ValueError(f"expected header {columns}")
    for row in reader:
        identifiers = row[:text_count]
        numbers = row[text_count:]
        if len(row) != len(columns.split(",")) or not all(key.strip() for key in identifiers):
            raise ValueError(f"invalid row at line {reader.line_num}")
        if any(not value.isascii() or not value.isdecimal() for value in numbers):
            raise ValueError(f"expected unsigned integer at line {reader.line_num}")
        yield (*identifiers, *map(int, numbers))


def review(orders, invoices):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(Path(__file__).with_name("migrations").joinpath("001.sql").read_text())
        with db:
            db.executemany("INSERT INTO approved VALUES (?,?)",
                           read_rows(orders, "po_line,unit_minor", 1))
            db.executemany("INSERT INTO billed VALUES (?,?,?,?)",
                           read_rows(invoices, "invoice_line,po_line,quantity,unit_minor", 2))
        matched = net = 0
        exceptions = []
        query = """SELECT invoice_line, po_line, quantity, billed.unit_minor, approved.unit_minor
                   FROM billed LEFT JOIN approved USING(po_line) ORDER BY invoice_line"""
        for line, po, qty, actual, approved in db.execute(query):
            if actual == approved:
                matched += 1
                continue
            delta = None if approved is None else qty * (actual - approved)
            if delta is not None:
                net += delta
            exceptions.append(dict(invoice_line=line, po_line=po, quantity=qty,
                                   billed_unit_minor=actual, approved_unit_minor=approved,
                                   variance_minor=delta))
        return dict(matched=matched, net_known_variance_minor=net, exceptions=exceptions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=Path)
    parser.add_argument("invoices", type=Path)
    args = parser.parse_args()
    try:
        with args.orders.open(encoding="utf-8-sig", newline="") as orders, args.invoices.open(
                encoding="utf-8-sig", newline="") as invoices:
            print(json.dumps(review(orders, invoices), indent=2))
    except (OSError, ValueError, OverflowError, csv.Error, sqlite3.Error) as error:
        parser.exit(2, f"Review failed: {error}\n")
