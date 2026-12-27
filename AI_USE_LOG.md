# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 9
- Student name: Lee Hui Zhen
- Matric no: A24CS0259
- Group ID: n/a
- AI level: 1
- Tools cited: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 27 December 2026, 3:10 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: "In clean_expression, why do we normalise labels first before dropping duplicates?"
- Output: Explained that labels with different spaces or cases like 'S01' and 's01 ' look different to pandas until we strip and upper-case them, so dropping duplicates first would miss them.
- Verified by: Checked data/expression_raw.csv and the Lab 9 instructions.
- My change: Put .str.strip() and .str.upper()/.str.lower() before drop_duplicates in clean_expression.
- Used in: src/tables.py (clean_expression)

## Entry 2

- Date: 27 December 2026, 3:25 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: review
- Prompt: "Can you check my tables.py to see if there are any bugs or formatting issues?"
- Output: Found an indentation error in clean_expression, pointed out that negative values should be checked before missing values in validate_table, and noted some extra blank spaces for ruff.
- Verified by: Ran python -m pytest and ruff check src in the terminal.
- My change: Fixed the indentation, reordered the checks in validate_table, and cleaned up the spacing until pytest and ruff passed.
- Used in: src/tables.py

## Entry 3

- Date: 27 December 2026, 3:32 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: explain
- Prompt: "What does validate='one_to_one' do in merge_metadata?"
- Output: Explained that it raises a MergeError if a sample ID appears twice in the metadata table, instead of silently duplicating rows during the merge.
- Verified by: Tested merge_metadata with a repeated row in sample_metadata.csv using pytest.
- My change: Added validate='one_to_one' to the left merge in merge_metadata.
- Used in: src/tables.py (merge_metadata)

## Entry 4

- Date: 27 December 2026, 3:40 PM
- Tool: Google (2026). Gemini. Retrieved 27 December 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: "What tests should I write in tests/test_lab09_tables.py for clean_expression?"
- Output: Suggested writing three tests for clean_expression: checking that the input table is not modified, checking that cleaning twice gives the same result, and testing the cleaning order on a small messy table.
- Verified by: Checked Lab 9 task T5 and ran python -m pytest (12 passed).
- My change: Added the three clean_expression tests into tests/test_lab09_tables.py alongside my merge_metadata tests.
- Used in: tests/test_lab09_tables.py