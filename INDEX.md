# Index
| Case | Claim | Log |
|---|---|---|
| fields_present | fields | logs/run.log:2 |
| tx_types | transaction types | logs/run.log:3 |
| entry_types | ledger entries | logs/run.log:4 |
| hash_present | definitions hash | logs/run.log:5 |
| unknown_field_rejected | unknown rejected | logs/run.log:6 |
| version_pinned | version | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_definitions.py; sha256sum -c MANIFEST.sha256
