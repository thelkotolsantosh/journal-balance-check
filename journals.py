"""Check posting balance per journal in a two-decimal currency export."""
import argparse
import csv
import re
import sys
from collections import defaultdict


def cents(value):
    if not value:
        return 0
    if not re.fullmatch(r"[0-9]{1,18}(?:\.[0-9]{1,2})?", value):
        raise ValueError("expected unsigned amount with at most two decimal places")
    whole, _, fraction = value.partition(".")
    return int(whole) * 100 + int(fraction.ljust(2, "0"))


def audit(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["journal", "line", "account", "debit", "credit"]:
        raise ValueError("unexpected CSV header")
    totals = defaultdict(lambda: [0, 0])
    seen = set()
    for row in reader:
        try:
            journal, line, account, debit, credit = (field.strip() for field in row)
            dr, cr = cents(debit), cents(credit)
            if not all((journal, line, account)) or bool(dr) == bool(cr):
                raise ValueError("identifiers and exactly one positive amount required")
            if (journal, line) in seen:
                raise ValueError("duplicate journal line")
        except ValueError as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
        seen.add((journal, line))
        totals[journal][0] += dr
        totals[journal][1] += cr
    if not totals:
        raise ValueError("no posting lines")
    return dict(sorted(totals.items()))


def money(amount):
    whole, fraction = divmod(abs(amount), 100)
    return f"{'-' if amount < 0 else ''}{whole}.{fraction:02}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export")
    args = parser.parse_args()
    try:
        with open(args.export, encoding="utf-8-sig", newline="") as stream:
            totals = audit(stream)
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f"journals: {exc}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["journal", "debit", "credit", "difference"])
    for journal, (dr, cr) in totals.items():
        writer.writerow([journal, money(dr), money(cr), money(dr - cr)])
    return int(any(dr != cr for dr, cr in totals.values()))


if __name__ == "__main__":
    sys.exit(main())
