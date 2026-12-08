# Purchase Price Variance Review

Compare invoice prices with approved purchase order lines before investigating supplier charges. This offline procurement module reports signed differences for a buyer or accounts payable reviewer.

## Quick start

Download the source with its migrations directory. From the root, use Python 3.9+ with bundled SQLite:

    python review.py examples/orders.csv examples/invoices.csv
    python -m unittest discover -s tests -v

The example has one matching line. Two invoices differ from approved prices by +1000 and -200 minor units. A third references an unknown PO. The net known variance is +800 minor units.

## Input and controls

Follow the UTF-8 CSV headers in examples. Each approved PO line has one unit price. Multiple unique invoice lines may reference it. Export one legal entity and currency per run, use identical units of measure, and exclude taxes and freight unless included consistently on both sides. Prices are unsigned integer minor units and quantities are positive integers. Key matching is exact.

The importer loads both snapshots transactionally into the schema in migrations/001.sql. A left join preserves unknown references for investigation. Python calculates signed line differences without floating-point rounding. Positive means billed above approved. Missing prices yield null and are excluded from the net. Inspect individual lines because opposite differences can cancel.

## Operations

The module implements snapshot reporting. Approval routing and ERP posting are outside its scope. Use filesystem permissions for local access control. Archive input snapshots, extraction metadata and the software version for recovery. Rerunning these inputs reproduces the JSON report. See [FAQ](faq.md).
