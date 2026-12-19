"""Assignment 2 - expression analysis toolkit (synthetic teaching data only).

Clean a dirty expression table, wrap it in a validated ExpressionDataset, merge metadata,
summarise groups, normalise counts with NumPy and rank genes by log2 fold change and a
Welch t-statistic (NumPy only). Nothing here is a real experiment.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GENE_PREFIX = "gene_"
CONDITIONS = ("control", "treated")
SCALES = ("raw", "cpm", "log2", "zscore")
SIGNED_SCALES = ("log2", "zscore")
CPM_FACTOR = 1_000_000
CLI_ARGUMENTS = 2


def gene_columns(df: pd.DataFrame) -> list[str]:
    """Names of the gene columns (they start with GENE_PREFIX), in table order."""
    return [col for col in df.columns if col.startswith(GENE_PREFIX)]


def clean_expression(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.

    Rules, in this order:
      1. sample ids: strip and upper‑case; condition labels: strip and lower‑case.
      2. gene columns are converted to numbers (text such as 'NA' becomes missing).
      3. a repeated sample id keeps the row with the fewest missing gene values
         (the first such row on a tie).
      4. rows with a negative gene value or a condition other than control or treated are dropped.
      5. remaining missing gene values are filled with that gene's median.
    Rows stay in file order. The log has the keys rows_in, rows_out, duplicates_removed,
    invalid_removed and missing_filled (all ints).
    """
    if not isinstance(raw, pd.DataFrame):
        raise TypeError("raw must be a pandas DataFrame")
    if "sample" not in raw.columns or "condition" not in raw.columns:
        raise ValueError("raw table must contain 'sample' and 'condition' columns")
    genes = gene_columns(raw)
    if not genes:
        raise ValueError("raw table must contain at least one gene_ column")

    work = raw.copy(deep=True)
    rows_in = len(work)

    # Rule 1: normalise sample ids and condition labels
    work["sample"] = work["sample"].str.strip().str.upper()
    work["condition"] = work["condition"].str.strip().str.lower()

    # Rule 2: convert gene columns to numbers ('NA' becomes NaN)
    for gene in genes:
        work[gene] = pd.to_numeric(work[gene], errors="coerce")

    # Rule 3: keep duplicate sample row with fewest missing values (first row on tie)
    work["_missing"] = work[genes].isna().sum(axis=1)
    work["_order"] = np.arange(len(work))
    before_dedup = len(work)
    work = work.sort_values(["sample", "_missing", "_order"], kind="stable").drop_duplicates(
        "sample", keep="first"
    )
    duplicates_removed = before_dedup - len(work)

    # Rule 4: drop rows with negative gene values or invalid conditions
    valid_sample = work["sample"].notna() & (work["sample"] != "")
    valid_condition = work["condition"].isin(CONDITIONS)
    no_negative = ~(work[genes] < 0).any(axis=1)
    keep = valid_sample & valid_condition & no_negative
    invalid_removed = int((~keep).sum())
    work = work.loc[keep].copy()

    # Rule 5: fill remaining missing gene values with each gene's median
    missing_filled = int(work[genes].isna().sum().sum())
    work[genes] = work[genes].fillna(work[genes].median())

    # Restore original file order and remove temporary helper columns
    work = (
        work.sort_values("_order", kind="stable")
        .drop(columns=["_missing", "_order"])
        .reset_index(drop=True)
    )

    log = {
        "rows_in": int(rows_in),
        "rows_out": int(len(work)),
        "duplicates_removed": int(duplicates_removed),
        "invalid_removed": int(invalid_removed),
        "missing_filled": int(missing_filled),
    }
    return work, log


class ExpressionDataset:
    """A validated samples x genes expression table. Instances are never changed after creation.

    The table has the columns sample, condition and at least one gene column. The constructor
    raises ValueError unless: both required columns exist, there is at least one sample and one
    gene column, sample ids are unique and not missing, every condition is control or treated,
    every gene column is numeric with no missing values, scale is one of SCALES, and gene values
    are not negative unless the scale is log2 or zscore. It raises TypeError if table is not a
    DataFrame. The table passed in is copied, never modified.
    """

    def __init__(
        self, table: pd.DataFrame, *, scale: str = "raw", cleaning_log: dict | None = None
    ):
        if not isinstance(table, pd.DataFrame):
            raise TypeError("table must be a pandas DataFrame")
        if scale not in SCALES:
            raise ValueError(f"scale must be one of {SCALES}, got {scale!r}")
        if "sample" not in table.columns or "condition" not in table.columns:
            raise ValueError("table must contain 'sample' and 'condition' columns")

        genes = gene_columns(table)
        if not genes:
            raise ValueError("table must contain at least one gene_ column")
        if len(table) < 1:
            raise ValueError("table must contain at least one sample")

        if table["sample"].isna().any():
            raise ValueError("sample ids must not be missing")
        if (table["sample"].astype(str).str.strip() == "").any():
            raise ValueError("sample ids must not be blank")
        if table["sample"].duplicated().any():
            raise ValueError("sample ids must be unique")

        if table["condition"].isna().any() or not table["condition"].isin(CONDITIONS).all():
            raise ValueError(f"every condition must be one of {CONDITIONS}")

        for gene in genes:
            if pd.api.types.is_bool_dtype(table[gene]) or not pd.api.types.is_numeric_dtype(
                table[gene]
            ):
                raise ValueError(f"gene column {gene!r} must be numeric")

        if table[genes].isna().any().any():
            raise ValueError("gene columns must not contain missing values")

        values = table[genes].to_numpy(dtype=float)
        if not np.isfinite(values).all():
            raise ValueError("gene values must be finite")
        if scale not in SIGNED_SCALES and (values < 0).any():
            raise ValueError(f"negative gene values are not allowed for scale {scale!r}")

        self._table = table.copy(deep=True)
        for gene in genes:
            self._table[gene] = self._table[gene].astype(float)
        self._genes = list(genes)
        self._scale = scale
        self._log = dict(cleaning_log) if cleaning_log is not None else {}

    @classmethod
    def from_raw(cls, raw: pd.DataFrame) -> "ExpressionDataset":
        """Clean a raw table with clean_expression and keep the cleaning log."""
        cleaned, log = clean_expression(raw)
        return cls(cleaned, scale="raw", cleaning_log=log)

    @property
    def table(self) -> pd.DataFrame:
        """A copy of the table, so callers cannot change the dataset by accident."""
        return self._table.copy(deep=True)

    @property
    def samples(self) -> list[str]:
        return list(self._table["sample"])

    @property
    def genes(self) -> list[str]:
        return list(self._genes)

    @property
    def scale(self) -> str:
        return self._scale

    @property
    def cleaning_log(self) -> dict:
        return dict(self._log)

    def __len__(self) -> int:
        return len(self._table)

    def __repr__(self) -> str:
        return (
            f"ExpressionDataset(samples={len(self)}, "
            f"genes={len(self._genes)}, scale={self._scale!r})"
        )

    def matrix(self) -> np.ndarray:
        """Float array with one row per gene and one column per sample (a copy)."""
        return np.array(self._table[self._genes].to_numpy(dtype=float).T, dtype=float, copy=True)

    def _rebuild(self, values: np.ndarray, scale: str) -> "ExpressionDataset":
        table = self.table
        table[self.genes] = values.T
        return ExpressionDataset(table, scale=scale, cleaning_log=self._log)

    def cpm(self) -> "ExpressionDataset":
        """Counts per million, per sample. Needs scale 'raw'; ValueError if a sample total is 0."""
        if self.scale != "raw":
            raise ValueError("cpm() needs scale 'raw'")
        values = self.matrix()
        totals = values.sum(axis=0, keepdims=True)
        if np.any(totals == 0):
            raise ValueError("a sample has a total of 0")
        return self._rebuild(values / totals * 1_000_000, "cpm")

    def log2(self, pseudocount: float = 1.0) -> "ExpressionDataset":
        """log2(value + pseudocount). Needs scale 'raw' or 'cpm'; pseudocount must be > 0."""
        if pseudocount <= 0:
            raise ValueError("pseudocount must be positive")
        if self.scale not in ("raw", "cpm"):
            raise ValueError("log2() needs scale 'raw' or 'cpm'")
        return self._rebuild(np.log2(self.matrix() + pseudocount), "log2")

    def zscore(self) -> "ExpressionDataset":
        """Standardise each gene across samples (population std, ddof=0).

        A gene with zero variance becomes all 0.0. ValueError if already scale 'zscore'.
        """
        if self.scale not in ("raw", "cpm", "log2"):
            raise ValueError("zscore() needs scale 'raw', 'cpm' or 'log2'")
        values = self.matrix()
        mean = values.mean(axis=1, keepdims=True)
        std = values.std(axis=1, ddof=0, keepdims=True)
        safe_std = np.where(std == 0, 1.0, std)
        z = np.where(std == 0, 0.0, (values - mean) / safe_std)
        return self._rebuild(z, "zscore")

    def filter_genes(self, min_cpm: float, min_samples: int) -> "ExpressionDataset":
        """Keep genes with CPM >= min_cpm in at least min_samples samples (raw counts needed).

        The kept genes keep their original column order and their original (raw) values.

        Raises:
            ValueError: if min_samples is below 1 or above the number of samples, or no gene passes.
        """
        if self.scale != "raw":
            raise ValueError("filter_genes() needs scale 'raw'")
        if min_samples < 1 or min_samples > len(self.samples):
            raise ValueError("min_samples must be between 1 and the number of samples")
        cpm_values = self.cpm().matrix()
        passes = (cpm_values >= min_cpm).sum(axis=1) >= min_samples
        if not passes.any():
            raise ValueError("no gene passes the filter")
        kept = np.array(self.genes)[passes].tolist()
        table = self.table[["sample", "condition", *kept]]
        return ExpressionDataset(
            table, scale="raw", cleaning_log=self.cleaning_log
        )

    def with_metadata(self, metadata: pd.DataFrame) -> pd.DataFrame:
        """Merge sample metadata onto the table (one row per sample on both sides).

        Extra metadata rows are ignored.

        Raises:
            ValueError: if metadata has no 'sample' column, repeats a sample id, or lacks a
                sample of the dataset.
        """
        meta_df = metadata.copy()
        if "sample" not in meta_df.columns:
            raise ValueError("metadata table missing required sample column")
        if meta_df["sample"].duplicated().any():
            raise ValueError("found duplicate sample entries inside metadata")

        table_copy = self.table.copy()
        dataset_samples = set(table_copy["sample"])
        meta_samples = set(meta_df["sample"])

        samples_not_in_meta = dataset_samples - meta_samples
        if len(samples_not_in_meta) > 0:
            raise ValueError(f"some dataset samples are absent in metadata: {sorted(samples_not_in_meta)}")

        merged = pd.merge(
            left=table_copy,
            right=meta_df,
            on="sample",
            how="left"
        )
        return merged

    def group_summary(
        self, by: str = "condition", metadata: pd.DataFrame | None = None
    ) -> pd.DataFrame:
        """Mean, sample standard deviation (ddof=1) and count of every gene per group.

        One row per group (sorted), first column `by`, then <gene>_mean, <gene>_std, <gene>_count.
        If `by` is not a column of the table, metadata is merged first.

        Raises:
            ValueError: if `by` cannot be found.
        """
        df = self.table.copy()
        if by not in df.columns:
            if metadata is None:
                raise ValueError(f"column '{by}' not in table; supply metadata")
            df = self.with_metadata(metadata)
            if by not in df.columns:
                raise ValueError(f"grouping key '{by}' not available after merging metadata")

        gene_cols = self.genes
        rows_list = []
        group_values = sorted(df[by].unique())

        for group_name in group_values:
            group_data = df[df[by] == group_name]
            record = {by: group_name}
            for gene_name in gene_cols:
                gene_values = group_data[gene_name].values
                record[f"{gene_name}_mean"] = np.mean(gene_values)
                record[f"{gene_name}_std"] = np.std(gene_values, ddof=1)
                record[f"{gene_name}_count"] = len(gene_values)
            rows_list.append(record)
        out_df = pd.DataFrame(rows_list)
        return out_df

    def rank_genes(self, top_n: int | None = None) -> pd.DataFrame:
        """Rank genes by |Welch t| (treated versus control), largest first, ties by gene name.
        Columns: rank (from 1), gene, mean_treated, mean_control, log2_fold_change, t_stat.
        t = (mean_t - mean_c) / sqrt(var_t / n_t + var_c / n_c) with var using ddof=1; t is 0.0
        when the denominator is 0. log2_fold_change is mean_t - mean_c when scale is 'log2',
        otherwise log2(mean_t / mean_c).
        Raises:
            ValueError: if scale is 'zscore', a group has fewer than 2 samples, top_n < 1,
                or a group mean is not positive when a ratio is needed.
        """
        if self.scale == "zscore":
            raise ValueError("rank_genes() cannot rank z-scores")
        if top_n is not None and top_n < 1:
            raise ValueError("top_n must be 1 or more")
        conditions = self._table["condition"].to_numpy()
        treated = conditions == "treated"
        control = conditions == "control"
        n_t = int(treated.sum())
        n_c = int(control.sum())
        if n_t < 2 or n_c < 2:
            raise ValueError("each group needs at least 2 samples")
        values = self.matrix()
        mean_t = values[:, treated].mean(axis=1)
        mean_c = values[:, control].mean(axis=1)
        var_t = values[:, treated].var(axis=1, ddof=1)
        var_c = values[:, control].var(axis=1, ddof=1)
        denom = np.sqrt(var_t / n_t + var_c / n_c)
        t_stat = np.zeros_like(mean_t)
        nonzero = denom > 0
        t_stat[nonzero] = (mean_t[nonzero] - mean_c[nonzero]) / denom[nonzero]
        if self.scale == "log2":
            log2_fc = mean_t - mean_c
        else:
            if (mean_t <= 0).any() or (mean_c <= 0).any():
                raise ValueError("group means must be positive to compute a fold-change ratio")
            log2_fc = np.log2(mean_t / mean_c)
        ranking = pd.DataFrame(
            {
                "gene": self.genes,
                "mean_treated": mean_t,
                "mean_control": mean_c,
                "log2_fold_change": log2_fc,
                "t_stat": t_stat,
            }
        )
        ranking["_abs_t"] = ranking["t_stat"].abs()
        ranking = ranking.sort_values(
            ["_abs_t", "gene"], ascending=[False, True], kind="stable"
        ).drop(columns="_abs_t")
        ranking.insert(0, "rank", np.arange(1, len(ranking) + 1))
        if top_n is not None:
            ranking = ranking.head(top_n)
        return ranking.reset_index(drop=True)
    def to_csv(self, path) -> Path:
        """Write the table to a CSV file (no index column); parent folders are created."""
        output_path = Path(path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        df_out = self.table.copy()
        df_out.to_csv(output_path, index=False)
        return output_path

def counts_to_dataset(counts: pd.DataFrame) -> ExpressionDataset:
    """Turn a genes x samples count table (first column 'gene') into a raw ExpressionDataset.

    The first half of the sample columns are 'control', the second half 'treated'.

    Raises:
        ValueError: if the 'gene' column is missing or a gene name does not start with GENE_PREFIX.
    """
    if "gene" not in counts.columns:
            raise ValueError("counts must have a 'gene' column")
    genes = counts["gene"].astype(str).tolist()
    if not all(name.startswith("gene_") for name in genes):
            raise ValueError("every gene name must start with 'gene_'")
    sample_cols = [c for c in counts.columns if c != "gene"]
    half = len(sample_cols) // 2
    table = pd.DataFrame(
            counts[sample_cols].to_numpy(dtype=float).T, columns=genes
        )
    table.insert(0, "sample", sample_cols)
    table.insert(
            1, "condition",
            ["control"] * half + ["treated"] * (len(sample_cols) - half),
        )
    return ExpressionDataset(table, scale="raw")


def export_ranking(ranking: pd.DataFrame, path, decimals: int = 4) -> Path:
    """Write a ranking table to CSV: numbers rounded to `decimals`, no index, parents created."""
    out_file = Path(path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    df_result = ranking.copy()
    numeric_cols = ["rank", "mean_treated", "mean_control", "log2_fold_change", "t_stat"]
    for col in numeric_cols:
        if col in df_result.columns:
            df_result[col] = df_result[col].round(decimals)
    df_result.to_csv(out_file, index=False)
    return out_file


def load_params(path) -> dict:
    """Read the group parameters (data/params.json) into a dict."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str] | None = None) -> int:
    """Command line: python src/a2_expression.py DATA_DIR OUT_DIR."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != CLI_ARGUMENTS:
        print("usage: python src/a2_expression.py data results")
        return 2
    data, out = Path(args[0]), Path(args[1])
    params = load_params(data / "params.json")

    dataset = ExpressionDataset.from_raw(pd.read_csv(data / "expression_raw.csv"))
    dataset.to_csv(out / "cleaned_expression.csv")
    metadata = pd.read_csv(data / "sample_metadata.csv")
    summary = dataset.group_summary("condition")
    summary.round(4).to_csv(out / "group_summary.csv", index=False)
    by_batch = dataset.group_summary("batch", metadata)
    by_batch.round(4).to_csv(out / "group_summary_batch.csv", index=False)
    export_ranking(dataset.rank_genes(params["top_n"]), out / "ranking_expression.csv")

    counts = counts_to_dataset(pd.read_csv(data / "counts_matrix.csv"))
    kept = counts.filter_genes(params["min_cpm"], params["min_samples"])
    logged = kept.cpm().log2(params["pseudocount"])
    export_ranking(logged.rank_genes(params["top_n"]), out / "ranking_counts.csv")
    logged.zscore().to_csv(out / "counts_zscore.csv")

    print("cleaning log:", dataset.cleaning_log)
    print(f"genes kept after the CPM filter: {len(kept.genes)} of {len(counts.genes)}")
    print(dataset)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
