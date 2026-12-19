# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 2
- Student name: Lee Hui Zhen, Wang Rongying, Muhammad Luqman Bin Mohd Azmi, Seah Zhang Jian
- Matric no: A24CS0259, X26EC0010, A24CS0138, A24CS0297
- Group ID: G01
- AI level: 2
- Tools cited: Google (2026). Gemini. Retrieved 16–20 December 2026 from https://gemini.google.com; Nous Research (2026). Hermes Agent. Retrieved 19–20 December 2026 from https://hermes-agent.nousresearch.com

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

## Entry 5

- Date: 19 December 2026, 10:00 PM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 19 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: git workflow guidance
- Prompt: "How do I work on our group GitHub repository from VS Code? I have not opened the folder yet - can you walk me through clone, git pull before editing, commit and push so that I stay in sync with my teammates?"
- Output: Walked me through cloning the group repository (C:/A Class/Y3-SEM 1/bioinf for programing/SECB3203-Assignment2-G01), creating the project `.venv` with Python 3.13 and installing requirements.txt, opening the folder in VS Code, and the sync loop (`git pull` before editing, then `git add`, `git commit`, `git push`). Explained that `git fetch` only updates the remote record and `git pull` is what changes my files, and that the brief does not require branches, so I worked directly on `main` like the rest of the group.
- Verified by: Ran `git status` and `git pull` in the VS Code terminal (fast-forward `b90d966..316c9ab`); ran `python -m pytest` in the activated `.venv` (Python 3.13.17, pytest 9.2.0) and got 10 passed, 1 failed.
- My change: no code change; used this workflow for all my commits below.
- Used in: git history (commits bc7cfdc, fb8f084, 1b8b108, d44084a)

## Entry 6

- Date: 20 December 2026, 12:40 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: debugging
- Prompt: "Has Member 2 pushed any new commits to our repository yet? After pulling, pytest fails with AttributeError: 'ExpressionDataset' object has no attribute 'rank_genes' and the pipeline fails on to_csv - can you help me find what went wrong in src/a2_expression.py?"
- Output: Checked `origin/main` and found that Member 2's pushed commits left `def rank_genes` and `def to_csv` at column 0, outside `ExpressionDataset`, so `pytest` failed with `AttributeError: 'ExpressionDataset' object has no attribute 'rank_genes'` and the pipeline failed with `AttributeError: 'ExpressionDataset' object has no attribute 'to_csv'`. Also `with_metadata` returned an `ExpressionDataset` instead of the merged DataFrame, so `group_summary("batch", metadata)` failed on `df.columns`.
- Verified by: Ran `python -m pytest` and `python src/a2_expression.py data results` before the fix and saw the two AttributeErrors; after the fix 12 passed, `ruff check src` gave `All checks passed!`, and the pipeline exited 0 and wrote the six files in `results/`.
- My change: Asked the assistant to apply the indentation fix and the with_metadata return change in src/a2_expression.py; read the diff, then ran pytest, ruff check src and the pipeline myself before committing bc7cfdc.
- Used in: src/a2_expression.py (`rank_genes`, `to_csv`, `with_metadata`)

## Entry 7

- Date: 20 December 2026, 1:00 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: code generation and tests (T4)
- Prompt: "I am doing Member 4's part, rank_genes with the Welch t-statistic and log2 fold change (T4). Can you guide me step by step on which code to write in src/a2_expression.py and what hand-checked test to add in tests/test_a2_expression.py, and check my numbers before I commit and push?"
- Output: Step-by-step guide for `rank_genes`: boolean masks for treated and control on `matrix()`, means and sample variances with ddof=1, Welch t with 0.0 when the denominator is 0, log2 fold change = mean_t − mean_c for scale `log2` and log2(mean_t / mean_c) otherwise, sort by |t| then gene name, `rank` column and `top_n`, plus the ValueError conditions. Also the hand-check numbers on a 4-sample table (gene_A: t = 2.8284, log2FC = 1.2224; gene_B: t = 0.5657, log2FC = 0.6521) and the code for two test functions.
- Verified by: `python -m pytest` → 12 passed after the hand-check test and 13 passed after the extra test; `ruff check src` → `All checks passed!`; `python src/a2_expression.py data results` → exit 0 with six files in `results/`; compared the ranking order and values with the hand calculation.
- My change: pasted `rank_genes` into `ExpressionDataset` in place of Member 2's misplaced one; added `test_rank_genes_matches_hand_calculation` (after pasting it in the wrong file, the assistant moved it from `src` to `tests`) and `test_rank_genes_ties_top_n_and_errors` to `tests/test_a2_expression.py`; committed fb8f084 and 1b8b108. I checked every suggestion against the brief (T4 formulas and error conditions) and accepted it; I did not reject any suggestion.
- Used in: src/a2_expression.py (`rank_genes`), tests/test_a2_expression.py

## Entry 8

- Date: 20 December 2026, 3:00 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: text drafting
- Prompt: "Can you help me check my Section 4 and Section 6 answers in docs/interpretation.md against our numbers in results/ranking_counts.csv, and help me reword them in simpler English so they read like my own writing?"
- Output: Rewrote Section 4 in short simple sentences covering (a)–(d) with my numbers from `results/ranking_counts.csv` (gene_07: mean_treated 17.53, mean_control 15.89, log2 fold change 1.63, t = 38.62) and wrote Section 6 (limits: data, method, code, and what a reviewer should NOT conclude).
- Verified by: Checked every number against `results/ranking_counts.csv` and `results/group_summary.csv`; `git diff docs/interpretation.md` shows only Sections 4 and 6 changed; `python -m pytest` still 13 passed.
- My change: Pasted the text into `docs/interpretation.md` after reading and wording it myself; committed d44084a.
- Used in: docs/interpretation.md (Sections 4 and 6)


## Group signatures

- Signed: Lee Hui Zhen, A24CS0259, 16 Dec 2026
- Signed: Seah Zhang Jian, A24CS0297, 20 Dec 2026
