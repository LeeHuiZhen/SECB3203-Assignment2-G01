# Interpretation - Expression Analysis Toolkit

Run the pipeline on YOUR data first (python src/a2_expression.py data results) and answer from YOUR numbers.
Write in your own words. Short, precise answers (3 to 6 sentences each) are better than long ones.
This file is marked by the lecturer. Group ID: G01

## 1. What the cleaning did

In `data/expression_raw.csv`, cleaning started with **41** rows (`rows_in = 41`) and produced **39** valid rows (`rows_out = 39`: **18** `control` and **21** `treated`), removing **1** duplicate sample (`duplicates_removed = 1`), dropping **1** invalid row (`invalid_removed = 1`), and imputing **3** missing gene values (`missing_filled = 3`). Normalising sample IDs and condition labels first (Rule 1) allowed duplicate rows with different casing (`Treated` vs. `treated`) to be matched and deduplicated while preserving file order (Rule 3). Dropping the row containing an impossible negative expression value before imputation (Rule 4) had the strongest direct impact on downstream accuracy, because retaining a negative value would skew that condition's mean, inflate within-group standard deviation, and distort the column median used in Rule 5. In addition, filling the 3 remaining missing cells with the pooled column median across all surviving samples (Rule 5) slightly reduces within-group variance and pulls imputed entries toward the overall median rather than a condition-specific mean.

## 2. The cleaned expression table

In `results/group_summary.csv` (18 `control` and 21 `treated` samples), **`gene_C`** differs most between treated and control, with a treated mean of **8.2333** and a control mean of **6.2056** (a difference of **2.0277**). In `results/group_summary_batch.csv`, the batch sample sizes are reasonably balanced—**B1** has **14** samples, **B2** has **12**, and **B3** has **13**—and batch-level gene means are fairly similar across batches (for example, `gene_C` ranges from 7.0462 to 7.6667 and `gene_D` from 5.6429 to 5.7083). Next, I would cross-tabulate `batch` against `condition` to verify that treated and control samples are balanced across B1, B2, and B3 rather than confounded with batch, and check for any batch-specific outliers.

## 3. The counts pipeline

The counts matrix started with 20 genes. After the CPM filter (min_cpm = 8000, min_samples = 6) 16 genes remained, so 4 genes were removed. Low-count genes are filtered before ranking because their CPM values are dominated by sampling noise: a change from 1 to 3 counts looks like a large fold change but carries almost no information, and such genes could take top ranks by chance.

The top three genes in results/ranking_counts.csv are gene_07 (log2FC = 1.6334, t = 38.6216), gene_08 (log2FC = -0.2384, t = -6.7479) and gene_10 (log2FC = -0.2247, t = -6.1310). Yes, the gene with the largest |t|, gene_07, is also the gene with the largest fold change. The two can still differ in general: the fold change only compares the two group means, while the Welch t-statistic also divides by the variability within each group. Genes 08 and 10 show this, because their fold changes are small but they rank 2nd and 3rd, since their values are very consistent within each group. A gene with a big fold change but very spread-out values in one group gets a smaller t than a gene with a modest fold change and very consistent values. Because the ranking runs after the log2 step, log2FC here is the difference between two log-scale means: positive means higher in treated, negative means lower in treated.

## 4. A large fold change with few samples

From `results/ranking_counts.csv`, the top gene is **gene_07** with mean_treated = 17.53 and mean_control = 15.89 (log2 scale), so the log2 fold change is 1.63 and the t-statistic is 38.62.

(a) The counts data only has 4 samples per group, so each mean is the average of 4 numbers. One unusual sample can move the mean quite a lot, so a mean of 4 values is not very stable. (b) The fold change only compares the two means, while the Welch t-statistic also divides by the spread inside each group, so a big fold change with very spread out values can still give a small t. Here t = 38.62, which means the difference between treated and control is large compared with the variation within each group of 4 samples. (c) This toolkit does not convert t into a p-value and has no correction for testing many genes (16 genes were ranked together). So I cannot say the result is statistically significant: with 16 genes one could look extreme just by chance, and with only 4 samples per group the t-statistic is itself unstable. This tells us that gene_07 is consistently higher in the treated samples of this synthetic data. It does NOT tell us that gene_07 is really differentially expressed, how big the real effect is, or that the treatment caused it. (d) Next I would add more replicates per group, compute Welch p-values and correct them for multiple testing (for example Benjamini-Hochberg), and validate gene_07 in a larger independent cohort.

## 5. Two tables, two answers

The cleaned expression table has **18 control and 21 treated** samples per group, whereas the counts table has only **4 samples per group**, so we should trust the expression ranking (`results/ranking_expression.csv`, led by `gene_C` with `t = 5.5465`) substantially more than the counts ranking (`results/ranking_counts.csv`, led by `gene_07` with `t = 38.6216`). With 18–21 replicates per group, sample means and standard deviations are much more stable and less sensitive to a single unusual sample, giving Welch's t-statistic greater reliability and power. In contrast, with only 4 samples per group, one outlier or unusually tight cluster can heavily skew the mean, standard deviation, and t-statistic. Therefore, the counts ranking should be treated as exploratory until validated with more replicates.

## 6. Limits of this work

1. Data: all the tables are synthetic teaching data, not real experiments, and the counts matrix only has 4 samples per group. The 3 missing values in the expression table were filled with the column median, which can make the within-group variation look a bit smaller than it really is.
2. Method: genes are ranked by |Welch t| without p-values and without any correction for testing many genes (16 genes were ranked together). The log2 fold change is only the difference between two group means, and the counts ranking depends on the values we chose in data/params.json (min_cpm = 8000, min_samples = 6, pseudocount = 0.5, top_n = 7).
3. Code: the tests use small hand-made tables, and the pipeline assumes the input is valid and does not check things like normality, so passing the tests does not mean the statistics are correct in a real study.

A reviewer should NOT conclude that any gene is truly differentially expressed, and NOT that the treatment caused the change in gene_07 (or gene_C in the expression table). With 4 samples per group and no p-values, this ranking is only a teaching example, not evidence.

