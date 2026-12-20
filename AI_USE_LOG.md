# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Assignment 2
- Student name: Lee Hui Zhen, Wang Rongying, Muhammad Luqman Bin Mohd Azmi, Seah Zhang Jian
- Matric no: A24CS0259, X26EC0010, A24CS0138, A24CS0297
- Group ID: G01
- AI level: 2
- Tools cited: Google (2026). Gemini. Retrieved 16–20 December 2026 from https://gemini.google.com; Nous Research (2026). Hermes Agent. Retrieved 19–20 December 2026 from https://hermes-agent.nousresearch.com; Anthropic (2026). Claude. Retrieved 20 December 2026 from https://claude.ai; ByteDance (2026). Doubao. Retrieved 19 December 2026 from https://www.doubao.com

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
- Purpose: other
- Prompt: "How do I work on our group GitHub repository from VS Code? I have not opened the folder yet - can you walk me through clone, git pull before editing, commit and push so that I stay in sync with my teammates?"
- Output: Walked me through cloning the group repository (C:/A Class/Y3-SEM 1/bioinf for programing/SECB3203-Assignment2-G01), creating the project `.venv` with Python 3.13 and installing requirements.txt, opening the folder in VS Code, and the sync loop (`git pull` before editing, then `git add`, `git commit`, `git push`). Explained that `git fetch` only updates the remote record and `git pull` is what changes my files, and that the brief does not require branches, so I worked directly on `main` like the rest of the group.
- Verified by: Ran `git status` and `git pull` in the VS Code terminal (fast-forward `b90d966..316c9ab`); ran `python -m pytest` in the activated `.venv` (Python 3.13.17, pytest 9.2.0) and got 10 passed, 1 failed.
- My change: no code change; used this workflow for all my commits below.
- Used in: git history (commits bc7cfdc, fb8f084, 1b8b108, d44084a)

## Entry 6

- Date: 20 December 2026, 12:40 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: debug
- Prompt: "Has Member 2 pushed any new commits to our repository yet? After pulling, pytest fails with AttributeError: 'ExpressionDataset' object has no attribute 'rank_genes' and the pipeline fails on to_csv - can you help me find what went wrong in src/a2_expression.py?"
- Output: Checked `origin/main` and found that Member 2's pushed commits left `def rank_genes` and `def to_csv` at column 0, outside `ExpressionDataset`, so `pytest` failed with `AttributeError: 'ExpressionDataset' object has no attribute 'rank_genes'` and the pipeline failed with `AttributeError: 'ExpressionDataset' object has no attribute 'to_csv'`. Also `with_metadata` returned an `ExpressionDataset` instead of the merged DataFrame, so `group_summary("batch", metadata)` failed on `df.columns`.
- Verified by: Ran `python -m pytest` and `python src/a2_expression.py data results` before the fix and saw the two AttributeErrors; after the fix 12 passed, `ruff check src` gave `All checks passed!`, and the pipeline exited 0 and wrote the six files in `results/`.
- My change: Asked the assistant to apply the indentation fix and the with_metadata return change in src/a2_expression.py; read the diff, then ran pytest, ruff check src and the pipeline myself before committing bc7cfdc.
- Used in: src/a2_expression.py (`rank_genes`, `to_csv`, `with_metadata`)

## Entry 7

- Date: 20 December 2026, 1:00 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: generate-code
- Prompt: "I am doing Member 4's part, rank_genes with the Welch t-statistic and log2 fold change (T4). Can you guide me step by step on which code to write in src/a2_expression.py and what hand-checked test to add in tests/test_a2_expression.py, and check my numbers before I commit and push?"
- Output: Step-by-step guide for `rank_genes`: boolean masks for treated and control on `matrix()`, means and sample variances with ddof=1, Welch t with 0.0 when the denominator is 0, log2 fold change = mean_t − mean_c for scale `log2` and log2(mean_t / mean_c) otherwise, sort by |t| then gene name, `rank` column and `top_n`, plus the ValueError conditions. Also the hand-check numbers on a 4-sample table (gene_A: t = 2.8284, log2FC = 1.2224; gene_B: t = 0.5657, log2FC = 0.6521) and the code for two test functions.
- Verified by: `python -m pytest` → 12 passed after the hand-check test and 13 passed after the extra test; `ruff check src` → `All checks passed!`; `python src/a2_expression.py data results` → exit 0 with six files in `results/`; compared the ranking order and values with the hand calculation.
- My change: pasted `rank_genes` into `ExpressionDataset` in place of Member 2's misplaced one; added `test_rank_genes_matches_hand_calculation` (after pasting it in the wrong file, the assistant moved it from `src` to `tests`) and `test_rank_genes_ties_top_n_and_errors` to `tests/test_a2_expression.py`; committed fb8f084 and 1b8b108. I checked every suggestion against the brief (T4 formulas and error conditions) and accepted it; I did not reject any suggestion.
- Used in: src/a2_expression.py (`rank_genes`), tests/test_a2_expression.py

## Entry 8

- Date: 20 December 2026, 3:00 AM
- Tool: Nous Research (2026). Hermes Agent. Retrieved 20 December 2026 from https://hermes-agent.nousresearch.com
- Purpose: generate-text
- Prompt: "Can you help me check my Section 4 and Section 6 answers in docs/interpretation.md against our numbers in results/ranking_counts.csv, and help me reword them in simpler English so they read like my own writing?"
- Output: Rewrote Section 4 in short simple sentences covering (a)–(d) with my numbers from `results/ranking_counts.csv` (gene_07: mean_treated 17.53, mean_control 15.89, log2 fold change 1.63, t = 38.62) and wrote Section 6 (limits: data, method, code, and what a reviewer should NOT conclude).
- Verified by: Checked every number against `results/ranking_counts.csv` and `results/group_summary.csv`; `git diff docs/interpretation.md` shows only Sections 4 and 6 changed; `python -m pytest` still 13 passed.
- My change: Pasted the text into `docs/interpretation.md` after reading and wording it myself; committed d44084a.
- Used in: docs/interpretation.md (Sections 4 and 6)

## Entry 9

- Date: 20 December 2026
- Tool: Anthropic (2026). Claude. Retrieved 20 December 2026 from https://claude.ai
- Purpose: generate-code
- Prompt: "can you guide me, im member 3 for this assignment and we already have the github repo" (with the assignment brief and the task table attached), then "alright i just cloned the repo inside my vscode, lets start with the first task, guide me one by one on what i should do on what file etc etc"
- Output: Step-by-step guidance for Member 3 and code for `cpm`, `log2`, `zscore`, `counts_to_dataset` and `filter_genes`, using NumPy axis operations and broadcasting (`sum(axis=0, keepdims=True)` for CPM, population std for z-score with zero-variance genes set to 0.0, and a CPM mask on `matrix()` for the filter).
- Verified by: Ran a small hand-checkable table (CPM columns summed to 1,000,000), then ran `counts_to_dataset` and `filter_genes` on `data/counts_matrix.csv` with the values from `data/params.json` (20 genes before the filter, 16 after, scale still raw); `ruff check src` reported `All checks passed!`.
- My change: Read each line and checked it against the T3 specification. `counts_to_dataset` raised an AttributeError when called as a class method, so I found that it is a module-level function and changed my test call; I fixed the indentation to match the file and committed the methods under my own name.
- Used in: src/a2_expression.py (`cpm`, `log2`, `zscore`, `counts_to_dataset`, `filter_genes`)

## Entry 10

- Date: 20 December 2026
- Tool: Anthropic (2026). Claude. Retrieved 20 December 2026 from https://claude.ai
- Purpose: generate-text
- Prompt: "here idk what to write" (with the Section 3 prompt from `docs/interpretation.md`), then "here fill it for me to copy and paste" (with my params and the top rows of `results/ranking_counts.csv`). The three tests were drafted by the assistant earlier in the same chat while I worked on T3.
- Output: Three tests for `tests/test_a2_expression.py` (CPM sums and zero-total error; log2 and z-score values, zero-variance gene and scale errors; `filter_genes` raw values and invalid inputs), and a Section 3 paragraph using my real values (`min_cpm = 8000`, `min_samples = 6`, top genes gene_07, gene_08 and gene_10).
- Verified by: Ran `python -m pytest` (13 passed) and `python src/a2_expression.py data results`; printed the top three rows of `results/ranking_counts.csv` and the gene with the largest absolute fold change, and checked that gene_07 has both the largest |t| and the largest fold change, so the answer in Section 3 is "Yes".
- My change: Fixed the indentation of the pasted `make_table` helper, which caused an IndentationError. I pasted the Section 3 text into `docs/interpretation.md`, reworded it in my own words, and removed all placeholders; I did not edit the other sections.
- Used in: tests/test_a2_expression.py, docs/interpretation.md (Section 3)

## Entry 11

- Date: 19 December 2026, 8:30 PM
- Tool: ByteDance (2026). Doubao. Retrieved 19 December 2026 from https://www.doubao.com
- Purpose: debug
- Prompt: "Guide me to design and troubleshoot the with_metadata and rank_genes methods in the ExpressionDataset class, check indentation, return type issues and AttributeError, make sure the implementation fits the test specification"
- Output: Outlined the validation logic for sample IDs in with_metadata and the statistical workflow for gene ranking; explained the root cause of AttributeError from misplaced method indentation; gave suggestions on returning a valid ExpressionDataset instance.
- Verified by: Checked syntax in VS Code, reviewed sample validation and ranking logic by myself.
- My change: Implemented `with_metadata` and `rank_genes` inside the ExpressionDataset class, adjusted indentation and corrected the return object.
- Used in: src/a2_expression.py


## Group signatures

- Signed: Lee Hui Zhen, A24CS0259, 16 Dec 2026
- Signed: Seah Zhang Jian, A24CS0297, 20 Dec 2026
- Signed: Muhammad Luqman bin Mohd Azmi, A24CS0138, 20 Dec 2026
- Signed: Wang Rongying, X26EC0010, 19 Dec 2026
