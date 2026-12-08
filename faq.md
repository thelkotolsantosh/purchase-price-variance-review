# Frequently asked questions

## 1. What does the review compare?

It compares each invoice line's unit price to the approved purchase order price.

## 2. What problem does it catch?

A unit-price increase on a large delivery can produce a material overcharge.

## 3. Who uses the output?

Buyers and AP reviewers can investigate the listed invoice line identifiers.

## 4. What findings are included?

Higher prices, lower prices and missing order references appear in the exception list.

## 5. Which language implements it?

Python handles import, arithmetic and JSON serialization.

## 6. Which database is required?

Python's bundled SQLite module holds the review data in memory.

## 7. What runtime do I need?

Use Python 3.9 or newer with sqlite3 enabled.

## 8. How do I install it?

Download the repository with its migrations directory and run from its root.

## 9. How do I choose the currency?

Prepare a separate pair of exports for each currency and legal entity.

## 10. How do I run the demo?

Run python review.py examples/orders.csv examples/invoices.csv.

## 11. Where is the schema?

migrations/001.sql defines the approved line and billed line tables.

## 12. How is exposure calculated?

Multiply billed quantity by invoiced unit price minus approved unit price.

## 13. What identifies an order line?

Use a unique composite identifier such as PO-10/2 in both exports.

## 14. What does the report contain?

A count of matching-price lines, exception details and the signed net known variance.

## 15. Can several invoices reference one order line?

Yes. Give each billed line its own unique ID.

## 16. What happens on invalid input?

The import fails with exit status 2 before writing a report.

## 17. Why is a variance null?

The approved order reference was absent, so its price difference is unknown.

## 18. How do I troubleshoot unexpected variance?

Check the unit of measure, cutoff, currency and approved price revision.

## 19. How do I run the tests?

Use python -m unittest discover -s tests -v.

## 20. How do I contribute?

Supply synthetic exports and a test covering the changed purchasing rule.

## 21. Are fractional quantities supported?

Use whole units only. Fractional quantities require an agreed scaling convention outside this module.

## 22. Can it post an adjustment?

It produces a read-only review for an authorized reviewer to investigate.

## 23. What might be added later?

Price tolerance rules and revision-effective dates could extend the current exact-price comparison.

## 24. How do I protect exports?

Keep invoice files and reports in access-controlled local folders.

## 25. How do I reproduce a result?

Retain both CSV snapshots, their extraction metadata and the exact project commit.
