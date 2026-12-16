# Interpretation - Expression Analysis Toolkit

Run the pipeline on YOUR data first (python src/a2_expression.py data results) and answer from YOUR numbers.
Write in your own words. Short, precise answers (3 to 6 sentences each) are better than long ones.
This file is marked by the lecturer. Group ID: G01

## 1. What the cleaning did

In `data/expression_raw.csv`, cleaning started with **41** rows (`rows_in = 41`) and produced **39** valid rows (`rows_out = 39`: **18** `control` and **21** `treated`), removing **1** duplicate sample (`duplicates_removed = 1`), dropping **1** invalid row (`invalid_removed = 1`), and imputing **3** missing gene values (`missing_filled = 3`). Normalising sample IDs and condition labels first (Rule 1) allowed duplicate rows with different casing (`Treated` vs. `treated`) to be matched and deduplicated while preserving file order (Rule 3). Dropping the row containing an impossible negative expression value before imputation (Rule 4) had the strongest direct impact on downstream accuracy, because retaining a negative value would skew that condition's mean, inflate within-group standard deviation, and distort the column median used in Rule 5. In addition, filling the 3 remaining missing cells with the pooled column median across all surviving samples (Rule 5) slightly reduces within-group variance and pulls imputed entries toward the overall median rather than a condition-specific mean.

## 2. The cleaned expression table

From results/group_summary.csv: which gene differs most between treated and control (difference of the two group means)?
Give the two means and the difference. Then look at results/group_summary_batch.csv: do the batches look balanced? What would you check next?

## 3. The counts pipeline

Give the number of genes before and after your CPM filter (min_cpm and min_samples from your params). Why do we filter low-count genes before ranking?
List your top three genes from results/ranking_counts.csv with log2_fold_change and t_stat. Is the gene with the largest |t| also the gene with the largest fold change? Why can the two differ?

## 4. A large fold change with few samples

Your counts data have only 4 samples per group. Your top gene has a large log2 fold change.
What does that tell you, and what does it NOT tell you? Mention (a) how stable a mean of 4 values is, (b) what the t-statistic adds,
(c) why a p-value and a correction for many genes are not in this toolkit and why that matters, and (d) what you would do next.

## 5. Two tables, two answers

The cleaned expression table has many more samples per group than the counts table. How should that change how much you trust each ranking?

## 6. Limits of this work

Name at least two limits (data, method, code) and one thing a reviewer should NOT conclude from your results.
