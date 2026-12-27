# SECB3203 Lab 9 - Pandas

Student: Lee Hui Zhen, A24CS0259

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check

## What is in this repository
- `src/tables.py` : load_expression, validate_table, clean_expression, merge_metadata, group_summary, to_long (my code)
- `data/` : synthetic expression_raw.csv, sample_metadata.csv and expression_ml.csv (read-only, never edit raw data)
- `tests/` : visible tests and my own tests (`test_lab09_tables.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic.

**Cleaning log for `data/expression_raw.csv`:**
`{'rows_in': 25, 'rows_out': 23, 'duplicates_removed': 1, 'invalid_removed': 1, 'missing_filled': 2}`

- 1 duplicate sample (`S01`) was removed, keeping the more complete row (`gene_B = 2.1`).
- 1 invalid row (`S11`, `gene_A = -4.0`) was dropped before computing column medians.
- 2 remaining missing `gene_B` values (`S08` and `S14`) were imputed with the post-filtering column median.

**Question for the collaborator:**
Why does sample `S11` have a negative `gene_A` value (`-4.0`) — was it a hand-typing error (e.g., an accidental minus sign) or a log-transformed/baseline-subtracted measurement that should not be mixed with raw expression values?
