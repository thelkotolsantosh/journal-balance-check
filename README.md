# Journal balance check
Review a single-currency general ledger export before posting. The checker totals debits and credits independently for each journal, so offsetting errors across two journals remain visible.

## Run
Download the repository and use Python 3.10 or newer from its root. All dependencies are in the standard library.

```sh
python journals.py examples/postings.csv
python -m unittest discover -s tests -v
```

The example intentionally returns exit 1. J001 balances at 125.25 per side. J002 has 40.00 debit and 39.50 credit, leaving a 0.50 debit difference.

## Export contract
Use the exact UTF-8 CSV header in examples/postings.csv. Provide journal ID, line ID, and account for every posting. One side must be positive and the other blank or zero. Use plain unsigned amounts with up to 18 integer digits and two fractional digits. Identifiers are case-sensitive. Line IDs are unique within a journal.

The report writes CSV to stdout, sorted by journal. Difference is debit minus credit. Exit 0 means all journals balance, 1 flags differences, and 2 indicates invalid input. The checker validates the entire export before writing the report. It makes no changes to the ledger. Read faq.md for limitations.
