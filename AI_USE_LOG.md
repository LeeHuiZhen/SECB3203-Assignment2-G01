# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 2
- Student name: Lee Hui Zhen, Wang Rongying, Muhammad Luqman Bin Mohd Azmi, Seah Zhang Jian
- Matric no: A24CS0259, X26EC0010, A24CS0138, A24CS0297
- Group ID: G01
- AI level: 2
- Tools cited: Google (2026). Gemini. Retrieved 16–20 December 2026 from https://gemini.google.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 16 December 2026, 9:30 PM
- Tool: Google (2026). Gemini. Retrieved 16 December 2026 from https://gemini.google.com
- Purpose: review
- Prompt: "I filled in all sections of GROUP_CONTRACT.md with our group members, matric numbers, roles, rules, and my signature. Can you check if everything is complete, if the roles look too fragmented, and if it is ready to push?"
- Output: Confirmed that all 8 headings and rules were complete, suggested shortening the role descriptions in Section 1 so they are easier to scan, and reminded teammates to commit their own signatures in Section 8.
- Verified by: Re-read all sections against the starter template and checked that no `<...>` placeholders remained in Sections 1–7.
- My change: Shortened the Section 1 role wording slightly for clarity and pushed `GROUP_CONTRACT.md` with my signature.
- Used in: GROUP_CONTRACT.md

## Entry 2

- Date: 16 December 2026, 10:05 PM
- Tool: Google (2026). Gemini. Retrieved 16 December 2026 from https://gemini.google.com
- Purpose: hint
- Prompt: "In clean_expression, how do I keep rows in original file order after dropping duplicate sample IDs by fewest missing values, and does my approach match what we learned in pandas?"
- Output: Suggested adding a temporary `_order` column before sorting with `kind="stable"` so ties keep the earlier row and surviving rows can be sorted back to their original order, while working on `raw.copy(deep=True)`.
- Verified by: Ran `python -m pytest tests/test_visible.py -k "clean_expression"` and `ruff check src`, and checked the log numbers on `data/expression_raw.csv`.
- My change: Implemented `gene_columns` and `clean_expression` using `.str.strip()`, `pd.to_numeric(..., errors="coerce")`, boolean masks, and post-Rule-4 column median imputation.
- Used in: src/a2_expression.py (`gene_columns`, `clean_expression`)

## Entry 3

- Date: 16 December 2026, 10:30 PM
- Tool: Google (2026). Gemini. Retrieved 16 December 2026 from https://gemini.google.com
- Purpose: review
- Prompt: "Can you check my ExpressionDataset __init__ validation, @property methods, and matrix() to make sure invalid tables raise errors and the original table cannot be modified?"
- Output: Checked all constructor checks (non-DataFrame `TypeError`, missing columns, duplicate or blank sample IDs, invalid conditions, missing/infinite values, and negative values on unsigned scales) and confirmed `.table` and `.matrix()` return copies.
- Verified by: Ran `python -m pytest tests/test_visible.py -k "clean_expression or dataset"` and `ruff check src` with zero issues.
- My change: Kept my validation checks and read-only properties, and verified `matrix()` transposes the data into a `genes x samples` float array copy.
- Used in: src/a2_expression.py (`ExpressionDataset`)

## Entry 4

- Date: 16 December 2026, 10:55 PM
- Tool: Google (2026). Gemini. Retrieved 16 December 2026 from https://gemini.google.com
- Purpose: tests-plan
- Prompt: "What 3 tests should I add in tests/test_a2_expression.py for gene_columns, clean_expression, and ExpressionDataset without repeating test_visible.py?"
- Output: Recommended testing `gene_columns` column order, all 5 cleaning rules with `raw.equals(snapshot)` to prove the input is unchanged, and `ExpressionDataset` `pytest.raises` checks plus copy isolation.
- Verified by: Ran `python -m pytest tests/test_a2_expression.py` (`3 passed`) and `ruff check --fix tests/test_a2_expression.py`.
- My change: Wrote `test_gene_columns_preserves_order`, `test_clean_expression_rules_and_input_unchanged`, and `test_dataset_validation_and_copies` in `tests/test_a2_expression.py`.
- Used in: tests/test_a2_expression.py




## Group signatures

- Signed: Lee Hui Zhen, A24CS0259, 16 Dec 2026