# Expression Analysis Toolkit (SECB3203 Assignment 2)

All data in this repository are synthetic teaching data, not experimental data.

## Group

- Group ID: G01
- Members: Lee Hui Zhen (A24CS0259), Wang Rongying (X26EC0010), Muhammad Luqman Bin Mohd Azmi (A24CS0138), Seah Zhang Jian (A24CS0297)

## What this project does

This toolkit cleans and analyses synthetic gene expression and raw count tables. `ExpressionDataset` validates sample tables on construction, stores an immutable internal copy of the data, and exposes read-only properties so callers cannot accidentally mutate raw inputs. The pipeline cleans `data/expression_raw.csv`, merges sample metadata, computes condition- and batch-level summaries, normalises and filters `data/counts_matrix.csv`, ranks genes by Welch's `|t|`, and writes six CSV outputs to `results/`.

## Set up

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```powershell
python src/a2_expression.py data results
```

This command writes six files to `results/`:

- `results/cleaned_expression.csv`: Cleaned expression table (39 valid samples: 18 `control`, 21 `treated`; 4 genes).
- `results/group_summary.csv`: Per-condition (`control`, `treated`) mean, sample standard deviation (`ddof=1`), and sample count for each gene.
- `results/group_summary_batch.csv`: Per-batch (`B1`, `B2`, `B3`) mean, sample standard deviation (`ddof=1`), and sample count for each gene after merging `data/sample_metadata.csv`.
- `results/ranking_expression.csv`: Genes from the cleaned expression table ranked by `|Welch t|` with `mean_treated`, `mean_control`, `log2_fold_change`, and `t_stat`.
- `results/ranking_counts.csv`: Top `top_n` genes from the filtered, CPM-normalised, `log2`-transformed counts table ranked by `|Welch t|`.
- `results/counts_zscore.csv`: Per-gene z-score table computed from the `log2(CPM + pseudocount)` counts dataset.

## Test and lint

```powershell
python -m pytest -v
ruff check src
```

## Our parameters

Our `pseudocount`, `min_cpm`, `min_samples` and `top_n` are stored in `data/params.json`:

- `pseudocount`: `0.5`
- `min_cpm`: `8000`
- `min_samples`: `6`
- `top_n`: `7`

They are read by `main()` and passed to the methods; they are not hard-coded into the methods.

## Design

`ExpressionDataset` never mutates its internal DataFrame: `__init__` stores a deep copy, `.table` and `.matrix()` return copies, and transforming methods (`from_raw`, `cpm`, `log2`, `zscore`, `filter_genes`, and module-level `counts_to_dataset`) return a new `ExpressionDataset` instance, while `with_metadata` and `group_summary` return a new `pandas.DataFrame`. Table cleaning, CSV I/O, metadata merging, group summaries, and ranking tables use `pandas`, while matrix extraction, CPM/log2/z-score transformations, gene filtering, and Welch `t`-statistic calculations use `numpy`.

## Results and interpretation

See [docs/interpretation.md](docs/interpretation.md) for the full analysis. The highest-ranked gene in the counts ranking (`results/ranking_counts.csv`) is `gene_07` (`t = 38.6216`, `log2_fold_change = 1.6334`).

## Limitations

- All inputs are synthetic teaching datasets rather than real biological experiments, and the counts matrix has only 4 samples per group.
- The pipeline ranks genes by `|Welch t|` without computing p-values or applying multiple-testing correction, so statistical significance cannot be claimed.
- Missing values in the expression table are imputed with the pooled column median across all surviving samples, which can slightly reduce within-group variance.

## Who did what

| Member | Main contributions | Commits |
|---|---|---|
| Lee Hui Zhen (`A24CS0259`) | `GROUP_CONTRACT.md`, `gene_columns`, `clean_expression`, `ExpressionDataset` core, unit tests, `docs/interpretation.md` Sec 1, repo hosting & merge integration | 12 |
| Wang Rongying (`X26EC0010`) | `with_metadata`, `group_summary`, `to_csv`, `export_ranking` drafts, `README.md`, `docs/interpretation.md` Sec 2 & 5 | 8 |
| Muhammad Luqman Bin Mohd Azmi (`A24CS0138`) | `cpm`, `log2`, `zscore`, `counts_to_dataset`, `filter_genes`, unit tests, `AI_USE_LOG.md` entries, `docs/interpretation.md` Sec 3 | 7 |
| Seah Zhang Jian (`A24CS0297`) | `rank_genes` (Welch `t` & `log2FC`), `with_metadata`/`to_csv` fixes, unit tests, `docs/interpretation.md` Sec 4 & 6 | 5 |

## AI use

See [AI_USE_LOG.md](AI_USE_LOG.md): AI tools were used under AI Level 2 for code hints, test planning, debugging, and drafting explanations, and every output was manually reviewed and verified with `pytest`, `ruff check src`, and pipeline runs.
