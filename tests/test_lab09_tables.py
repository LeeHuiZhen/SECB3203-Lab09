from pathlib import Path

import pandas as pd
import pytest

from tables import (
    clean_expression,
    group_summary,
    load_expression,
    merge_metadata,
    to_long,
)

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = load_expression(DATA / "expression_raw.csv")
META = pd.read_csv(DATA / "sample_metadata.csv")
CLEAN, _ = clean_expression(RAW)


def test_clean_expression_does_not_modify_input():
    raw = load_expression(DATA / "expression_raw.csv")
    snapshot = raw.copy()
    clean_expression(raw)
    pd.testing.assert_frame_equal(raw, snapshot)


def test_clean_expression_is_idempotent():
    clean1, _ = clean_expression(RAW)
    clean2, log2 = clean_expression(clean1)
    pd.testing.assert_frame_equal(clean1, clean2)
    assert log2 == {
        "rows_in": 23,
        "rows_out": 23,
        "duplicates_removed": 0,
        "invalid_removed": 0,
        "missing_filled": 0,
    }


def test_clean_expression_order_of_steps():
    messy = pd.DataFrame(
        {
            "sample": [" s01 ", "S01", "S02", "S03", "S04"],
            "gene_A": ["NA", "4.0", "-100.0", "6.0", "NA"],
            "gene_B": ["2.0", "3.0", "5.0", "7.0", "9.0"],
            "condition": ["Treated ", "treated", "control", "control", "control"],
        }
    )
    cleaned, log = clean_expression(messy)
    assert list(cleaned["sample"]) == ["S01", "S03", "S04"]
    assert list(cleaned["condition"]) == ["treated", "control", "control"]
    # Median of valid gene_A values [4.0, 6.0] is 5.0 (not pulled down by -100.0)
    assert cleaned.loc[2, "gene_A"] == pytest.approx(5.0)
    assert log == {
        "rows_in": 5,
        "rows_out": 3,
        "duplicates_removed": 1,
        "invalid_removed": 1,
        "missing_filled": 1,
    }


def test_merge_keeps_every_sample():
    assert len(merge_metadata(CLEAN, META)) == len(CLEAN)


def test_unmatched_sample_raises():
    with pytest.raises(ValueError, match="without metadata"):
        merge_metadata(CLEAN, META[META["sample"] != "S02"])


def test_repeated_key_is_not_silent():
    with pytest.raises(pd.errors.MergeError):
        merge_metadata(CLEAN, pd.concat([META, META.iloc[[0]]]))


def test_group_summary_and_to_long():
    merged = merge_metadata(CLEAN, META)
    summary = group_summary(merged, "condition", ["gene_A", "gene_B"])
    assert list(summary.columns) == [
        "condition",
        "gene_A_mean",
        "gene_A_std",
        "gene_A_count",
        "gene_B_mean",
        "gene_B_std",
        "gene_B_count",
    ]
    long_df = to_long(merged, ["sample", "condition"])
    assert list(long_df.columns) == ["sample", "condition", "gene", "expression"]
    assert len(long_df) == len(merged) * 2