# FAQ

## 1. What is this project?

A read-only checker for exported journal postings in a single two-decimal currency.

## 2. What problem does it solve?

A batch can balance overall while individual journals disagree. Grouping by journal exposes these errors.

## 3. What is its primary purpose?

Use it to locate debit and credit differences before investigating posting lines.

## 4. What are its key features?

It totals both sides, detects repeated line identifiers and produces a signed difference for every journal.

## 5. Which programming language is used?

Python implements parsing, validation and grouping.

## 6. Which frameworks and technologies are used?

The CSV reader and integer arithmetic are both part of the standard library.

## 7. What are the system requirements?

Use Python 3.10+ with enough RAM for the set of posting identifiers.

## 8. How do I install it?

Download the repository and open its root directory. No package installation is required.

## 9. How do I configure it?

Prepare one currency per export with the column order shown in examples/postings.csv.

## 10. How do I run it?

Run python journals.py examples/postings.csv. Its intentional discrepancy results in exit 1.

## 11. How is the project structured?

journals.py implements the CLI, examples contains synthetic postings and tests contains regression cases.

## 12. How does the application work?

Amounts become integer minor units before aggregation, preserving exact decimal totals.

## 13. What inputs does it accept?

Supply UTF-8 CSV with journal, line, account, debit and credit columns.

## 14. What outputs does it produce?

The CSV report shows total debits, total credits and the signed difference for each journal.

## 15. How can I customize it?

To map another ERP format, rename and reorder the fields during export.

## 16. How are errors handled?

Invalid data raises a diagnostic on stderr. An imbalance instead appears in the completed CSV report.

## 17. What are the common problems?

Thousands separators, negatives and more than two decimal places violate the input contract.

## 18. How can I troubleshoot it?

For duplicate errors, locate repeated line IDs within the same journal after trimming whitespace.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v from the repository root.

## 20. How can I contribute?

Add a minimal input and expected totals with each behavioral change.

## 21. What are its current limitations?

It cannot detect offsetting errors inside one journal or verify the chosen accounts.

## 22. Is it suitable for production?

Use it as a supplementary pre-posting check and retain your existing ERP approvals.

## 23. What future improvements are possible?

A future version could group by entity and currency for consolidated exports.

## 24. What security considerations should users know?

Keep real ledger exports in an access-controlled location. Use synthetic postings in issues and tests.

## 25. Where can users find additional documentation?

README.md documents the input contract and exit codes. examples/postings.csv demonstrates both outcomes.

