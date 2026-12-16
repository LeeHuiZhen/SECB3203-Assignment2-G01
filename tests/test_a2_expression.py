"""Unit tests for the Assignment 2 expression analysis toolkit."""

import numpy as np
import pandas as pd
import pytest

from a2_expression import ExpressionDataset, clean_expression, gene_columns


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
