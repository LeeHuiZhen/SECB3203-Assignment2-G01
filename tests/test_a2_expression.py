"""Unit tests for the Assignment 2 expression analysis toolkit."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from a2_expression import (
    ExpressionDataset,
    clean_expression,
    counts_to_dataset,
    export_ranking,
    gene_columns,
)


def valid_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_A": [2.0, 4.0, 8.0, 10.0],
            "gene_B": [5.0, 5.0, 5.0, 5.0],
        }
    )


def test_gene_columns_preserves_order():
    df = pd.DataFrame(
        {"sample": ["S1"], "gene_Z": [1.0], "condition": ["control"], "gene_A": [2.0]}
    )
    assert gene_columns(df) == ["gene_Z", "gene_A"]


def test_clean_expression_rules_and_input_unchanged():
    raw = pd.DataFrame(
        {
            "sample": [" s1 ", "S1", "s2", "s3", "s4"],
            "condition": ["Treated ", "treated", "CONTROL", "unknown", "control"],
            "gene_A": ["NA", "4.0", "-1.0", "5.0", "6.0"],
            "gene_B": ["2.0", "3.0", "4.0", "5.0", "NA"],
        }
    )
    snapshot = raw.copy(deep=True)
    cleaned, log = clean_expression(raw)

    assert raw.equals(snapshot)
    assert list(cleaned["sample"]) == ["S1", "S4"]
    assert list(cleaned["condition"]) == ["treated", "control"]
    assert cleaned.loc[0, "gene_B"] == pytest.approx(3.0)
    assert cleaned.loc[1, "gene_B"] == pytest.approx(3.0)
    assert log == {
        "rows_in": 5,
        "rows_out": 2,
        "duplicates_removed": 1,
        "invalid_removed": 2,
        "missing_filled": 1,
    }


def test_dataset_validation_and_copies():
    with pytest.raises(TypeError):
        ExpressionDataset({"sample": ["S1"], "condition": ["control"], "gene_A": [1.0]})

    dup = valid_df()
    dup.loc[1, "sample"] = "S1"
    with pytest.raises(ValueError):
        ExpressionDataset(dup)

    neg = valid_df()
    neg.loc[0, "gene_A"] = -0.5
    with pytest.raises(ValueError):
        ExpressionDataset(neg, scale="raw")

    inf_df = valid_df()
    inf_df.loc[0, "gene_A"] = np.inf
    with pytest.raises(ValueError):
        ExpressionDataset(inf_df)

    signed = valid_df()
    signed.loc[0, "gene_A"] = -1.5
    ds_signed = ExpressionDataset(signed, scale="log2")
    assert ds_signed.scale == "log2"

    df = valid_df()
    ds = ExpressionDataset(df)
    df.loc[0, "gene_A"] = 999.0

    out_table = ds.table
    out_table.loc[0, "gene_A"] = 888.0

    out_mat = ds.matrix()
    out_mat[0, 0] = 777.0

    assert ds.matrix()[0, 0] == pytest.approx(2.0)


def make_table(**genes):
    """Small helper: 4 samples, 2 controls then 2 treated."""
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
        }
    )
    for name, values in genes.items():
        table[name] = values
    return table


def test_cpm_sums_to_one_million_and_zero_total_fails():
    ds = ExpressionDataset(make_table(gene_A=[10, 30, 20, 40], gene_B=[90, 70, 80, 60]))
    before = ds.matrix()
    out = ds.cpm()
    assert out.scale == "cpm"
    assert np.allclose(out.matrix().sum(axis=0), 1_000_000)
    assert ds.scale == "raw"                      # original unchanged
    assert np.array_equal(ds.matrix(), before)
    empty = ExpressionDataset(make_table(gene_A=[0, 1, 1, 1], gene_B=[0, 1, 1, 1]))
    with pytest.raises(ValueError):
        empty.cpm()                               # sample S1 has total 0


def test_log2_and_zscore_values_and_scale_errors():
    ds = ExpressionDataset(make_table(gene_A=[0, 1, 3, 7], gene_C=[5, 5, 5, 5]))
    assert np.allclose(ds.log2(1.0).matrix()[0], [0, 1, 2, 3])  # log2(1), 2, 4, 8
    z = ds.zscore().matrix()
    assert np.isclose(z[0].mean(), 0.0)
    assert np.isclose(z[0].std(ddof=0), 1.0)
    assert np.all(z[1] == 0.0)                    # zero-variance gene
    with pytest.raises(ValueError):
        ds.log2(0)                                # pseudocount must be > 0
    with pytest.raises(ValueError):
        ds.zscore().log2()                        # log2 needs raw or cpm
    with pytest.raises(ValueError):
        ds.log2().cpm()                           # cpm needs raw


def test_filter_genes_keeps_raw_values_and_checks_inputs():
    ds = ExpressionDataset(make_table(gene_A=[990] * 4, gene_B=[10] * 4))
    out = ds.filter_genes(min_cpm=50_000, min_samples=4)
    assert out.genes == ["gene_A"]                # gene_B has CPM 10,000
    assert out.scale == "raw"
    assert np.all(out.matrix() == 990)            # raw values, not CPM
    assert ds.genes == ["gene_A", "gene_B"]       # original unchanged
    with pytest.raises(ValueError):
        ds.filter_genes(min_cpm=50_000, min_samples=0)
    with pytest.raises(ValueError):
        ds.filter_genes(min_cpm=50_000, min_samples=5)   # only 4 samples
    with pytest.raises(ValueError):
        ds.filter_genes(min_cpm=2_000_000, min_samples=1)  # nothing passes


def test_rank_genes_matches_hand_calculation():
    """Hand check: gene_A control [1, 2] vs treated [3, 4]; gene_B control [4, 3] vs treated [2, 9]."""
    ds = ExpressionDataset(make_table(gene_A=[1, 2, 3, 4], gene_B=[4, 3, 2, 9]))
    ranking = ds.rank_genes()
    assert list(ranking.columns) == [
        "rank", "gene", "mean_treated", "mean_control", "log2_fold_change", "t_stat"
    ]
    assert list(ranking["gene"]) == ["gene_A", "gene_B"]
    assert list(ranking["rank"]) == [1, 2]
    a = ranking.iloc[0]
    assert a["mean_treated"] == pytest.approx(3.5)
    assert a["mean_control"] == pytest.approx(1.5)
    assert a["t_stat"] == pytest.approx(2.8284, abs=1e-4)
    assert a["log2_fold_change"] == pytest.approx(1.2224, abs=1e-4)
    b = ranking.iloc[1]
    assert b["mean_treated"] == pytest.approx(5.5)
    assert b["mean_control"] == pytest.approx(3.5)
    assert b["t_stat"] == pytest.approx(0.5657, abs=1e-4)
    assert b["log2_fold_change"] == pytest.approx(0.6521, abs=1e-4)


def test_rank_genes_ties_top_n_and_errors():
    # identical genes tie on |t|, so the order is by gene name (A to Z)
    tied = ExpressionDataset(make_table(gene_A=[1, 2, 3, 4], gene_B=[1, 2, 3, 4]))
    ranking = tied.rank_genes()
    assert list(ranking["gene"]) == ["gene_A", "gene_B"]
    assert list(ranking["rank"]) == [1, 2]
    assert ranking.loc[0, "t_stat"] == pytest.approx(2.8284, abs=1e-4)

    # top_n keeps only the first rows
    assert list(tied.rank_genes(1)["gene"]) == ["gene_A"]

    # log2 scale: fold change is the difference of the means, no ratio needed
    logged = ExpressionDataset(make_table(gene_A=[0.0, 1.0, 2.0, 4.0]), scale="log2")
    out = logged.rank_genes()
    assert out.loc[0, "log2_fold_change"] == pytest.approx(2.5)
    assert out.loc[0, "t_stat"] == pytest.approx(2.2361, abs=1e-4)

    # errors: top_n < 1, zscore scale, non-positive mean, fewer than 2 samples per group
    with pytest.raises(ValueError):
        tied.rank_genes(0)
    with pytest.raises(ValueError):
        ExpressionDataset(make_table(gene_A=[1.0, 2.0, 3.0, 4.0]), scale="zscore").rank_genes()
    with pytest.raises(ValueError):
        ExpressionDataset(make_table(gene_A=[0.0, 0.0, 1.0, 1.0])).rank_genes()
    one_each = pd.DataFrame(
        {"sample": ["S1", "S2"], "condition": ["control", "treated"], "gene_A": [1.0, 2.0]}
    )
    with pytest.raises(ValueError):
        ExpressionDataset(one_each).rank_genes()


def test_with_metadata_merges_and_validates():
    ds = ExpressionDataset(valid_df())
    meta = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4", "EXTRA"],
            "batch": ["B1", "B1", "B2", "B2", "B3"],
        }
    )
    meta_snapshot = meta.copy(deep=True)

    merged = ds.with_metadata(meta)
    assert isinstance(merged, pd.DataFrame)
    assert len(merged) == 4
    assert list(merged["batch"]) == ["B1", "B1", "B2", "B2"]
    assert meta.equals(meta_snapshot)

    with pytest.raises(ValueError):
        ds.with_metadata(pd.DataFrame({"id": ["S1"], "batch": ["B1"]}))
    with pytest.raises(ValueError):
        ds.with_metadata(
            pd.DataFrame(
                {"sample": ["S1", "S1", "S2", "S3", "S4"], "batch": ["B1"] * 5}
            )
        )
    with pytest.raises(ValueError):
        ds.with_metadata(pd.DataFrame({"sample": ["S1", "S2"], "batch": ["B1", "B1"]}))


def test_group_summary_by_condition_and_metadata():
    ds = ExpressionDataset(valid_df())
    by_cond = ds.group_summary("condition")
    assert list(by_cond.columns) == [
        "condition",
        "gene_A_mean",
        "gene_A_std",
        "gene_A_count",
        "gene_B_mean",
        "gene_B_std",
        "gene_B_count",
    ]
    assert list(by_cond["condition"]) == ["control", "treated"]
    assert by_cond.loc[0, "gene_A_mean"] == pytest.approx(3.0)
    assert by_cond.loc[0, "gene_A_std"] == pytest.approx(np.sqrt(2.0))
    assert by_cond.loc[0, "gene_A_count"] == 2

    meta = pd.DataFrame(
        {"sample": ["S1", "S2", "S3", "S4"], "batch": ["B2", "B1", "B2", "B2"]}
    )
    by_batch = ds.group_summary("batch", meta)
    assert list(by_batch["batch"]) == ["B1", "B2"]
    assert pd.isna(by_batch.loc[0, "gene_A_std"])
    assert by_batch.loc[0, "gene_A_count"] == 1
    assert by_batch.loc[1, "gene_A_count"] == 3

    with pytest.raises(ValueError):
        ds.group_summary("batch")
    with pytest.raises(ValueError):
        ds.group_summary("missing_col", meta)


def test_counts_to_dataset_and_csv_exports(tmp_path):
    counts = pd.DataFrame(
        {
            "gene": ["gene_01", "gene_02"],
            "C1": [10, 20],
            "C2": [15, 25],
            "T1": [30, 40],
            "T2": [35, 45],
        }
    )
    ds = counts_to_dataset(counts)
    assert ds.scale == "raw"
    assert list(ds.table["condition"]) == ["control", "control", "treated", "treated"]

    with pytest.raises(ValueError):
        counts_to_dataset(counts.rename(columns={"gene": "id"}))
    with pytest.raises(ValueError):
        counts_to_dataset(pd.DataFrame({"gene": ["bad_01"], "C1": [1], "T1": [2]}))

    out_csv = ds.to_csv(tmp_path / "nested" / "raw.csv")
    assert isinstance(out_csv, Path) and out_csv.exists()
    assert list(pd.read_csv(out_csv).columns) == ["sample", "condition", "gene_01", "gene_02"]

    ranking = ds.rank_genes()
    ranking_snapshot = ranking.copy(deep=True)
    out_rank = export_ranking(ranking, tmp_path / "sub" / "rank.csv", decimals=2)
    assert isinstance(out_rank, Path) and out_rank.exists()
    assert ranking.equals(ranking_snapshot)
    written = pd.read_csv(out_rank)
    assert written.loc[0, "t_stat"] == pytest.approx(round(float(ranking.loc[0, "t_stat"]), 2))
