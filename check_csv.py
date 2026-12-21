"""Validate a synthetic invoice export, without altering its input."""
import argparse
import csv
import re
from datetime import date
from pathlib import Path


def audit(source):
    rows = csv.reader(source, strict=True)
    findings, seen = [], set()
    try:
        if next(rows, []) != ["invoice_id", "amount_kopecks", "issued"]:
            return [(1, "unexpected_header")]
        for row in rows:
            line = rows.line_num
            if len(row) != 3:
                findings.append((line, "wrong_column_count"))
                continue
            invoice, amount, issued = row
            if not invoice.strip():
                findings.append((line, "blank_id"))
            elif invoice in seen:
                findings.append((line, "duplicate_id"))
            seen.add(invoice)
            if not re.fullmatch(r"[0-9]+", amount) or not amount.strip("0"):
                findings.append((line, "invalid_amount"))
            try:
                if date.fromisoformat(issued).isoformat() != issued:
                    raise ValueError
            except ValueError:
                findings.append((line, "invalid_date"))
    except csv.Error:
        findings.append((rows.line_num, "malformed_csv"))
    return findings


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as stream:
            result = audit(stream)
    except (OSError, UnicodeError) as err:
        parser.exit(2, f"Cannot read input: {err}\n")
    for line, code in result:
        print(f"{line}: {code}")
    raise SystemExit(int(bool(result)))
