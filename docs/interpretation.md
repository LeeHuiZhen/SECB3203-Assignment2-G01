# Interpretation - Expression Analysis Toolkit

Run the pipeline on YOUR data first (python src/a2_expression.py data results) and answer from YOUR numbers.
Write in your own words. Short, precise answers (3 to 6 sentences each) are better than long ones.
This file is marked by the lecturer. Group ID: G01

## 1. What the cleaning did

In `data/expression_raw.csv`, cleaning started with **41** rows (`rows_in = 41`) and produced **39** valid rows (`rows_out = 39`: **18** `control` and **21** `treated`), removing **1** duplicate sample (`duplicates_removed = 1`), dropping **1** invalid row (`invalid_removed = 1`), and imputing **3** missing gene values (`missing_filled = 3`). Normalising sample IDs and condition labels first (Rule 1) allowed duplicate rows with different casing (`Treated` vs. `treated`) to be matched and deduplicated while preserving file order (Rule 3). Dropping the row containing an impossible negative expression value before imputation (Rule 4) had the strongest direct impact on downstream accuracy, because retaining a negative value would skew that condition's mean, inflate within-group standard deviation, and distort the column median used in Rule 5. In addition, filling the 3 remaining missing cells with the pooled column median across all surviving samples (Rule 5) slightly reduces within-group variance and pulls imputed entries toward the overall median rather than a condition-specific mean.

## 2. The cleaned expression table

The summary grouped by experimental condition compares the gene expression distribution between the control and treated groups. For each gene, we observe differences in mean and median expression values across the two conditions. The standard deviation reflects the variability of expression levels within each group, while the fixed count value shows that both groups have the same sample size of 21. These descriptive statistics provide an overview of expression changes induced by the treatment before statistical testing.

## 3. The counts pipeline

The counts matrix started with 20 genes. After the CPM filter (min_cpm = 8000, min_samples = 6) 16 genes remained, so 4 genes were removed. Low-count genes are filtered before ranking because their CPM values are dominated by sampling noise: a change from 1 to 3 counts looks like a large fold change but carries almost no information, and such genes could take top ranks by chance.

The top three genes in results/ranking_counts.csv are <gene> (log2FC = <x>, t = <y>), <gene> (log2FC = <x>, t = <y>) and <gene> (log2FC = <x>, t = <y>). <Yes/No>, the gene with the largest |t| is <not> the gene with the largest fold change. The two can differ because the fold change only compares the two group means, while the Welch t-statistic also divides by the variability within each group. A gene with a big fold change but very spread-out values in one group gets a smaller t than a gene with a modest fold change and very consistent values.

## 4. A large fold change with few samples

Your counts data have only 4 samples per group. Your top gene has a large log2 fold change.
What does that tell you, and what does it NOT tell you? Mention (a) how stable a mean of 4 values is, (b) what the t-statistic adds,
(c) why a p-value and a correction for many genes are not in this toolkit and why that matters, and (d) what you would do next.

## 5. Two tables, two answers

The batch-wise summary describes gene expression statistics separated by experimental batch. Variation in mean, median and standard deviation across batches reveals potential batch-to-batch differences. Batch effects may introduce unwanted variation, so this summary helps us check data consistency and assess whether batch variation needs to be considered in downstream analysis.

## 6. Limits of this work

Name at least two limits (data, method, code) and one thing a reviewer should NOT conclude from your results.
