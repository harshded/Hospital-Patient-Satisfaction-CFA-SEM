"""Unit tests & privacy guards for Project #12 (Hospital Patient Satisfaction CFA/SEM)."""

from __future__ import annotations

import pathlib
import pytest

from src.sem_patient_satisfaction import (
    MEASUREMENT_MODEL_STATA,
    STRUCTURAL_PATHS_STATA,
    compute_construct_validity,
    compute_fornell_larcker_check,
    simulate_satisfaction_uplift,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_convergent_validity_ave_and_cr_all_pass() -> None:
    validity = compute_construct_validity()
    assert len(validity) == 4
    assert len(MEASUREMENT_MODEL_STATA) == 8
    for row in validity:
        assert row["ave"] >= 0.70
        assert row["composite_reliability"] >= 0.85
        assert row["convergent_valid"] is True


def test_fornell_larcker_discriminant_validity_all_pass() -> None:
    fl = compute_fornell_larcker_check()
    assert len(fl) == 4
    for row in fl:
        assert row["sqrt_ave"] > row["max_inter_construct_abs_r"]
        assert row["discriminant_valid"] is True


def test_structural_uplift_prioritizes_sp_and_mq_over_fq_and_ss() -> None:
    sp_only = simulate_satisfaction_uplift(1.0, 0.0, 0.0, 0.0)
    mq_only = simulate_satisfaction_uplift(0.0, 1.0, 0.0, 0.0)
    fq_only = simulate_satisfaction_uplift(0.0, 0.0, 1.0, 0.0)
    ss_only = simulate_satisfaction_uplift(0.0, 0.0, 0.0, 1.0)

    assert sp_only["total_satisfaction_lift"] == pytest.approx(0.26)
    assert mq_only["total_satisfaction_lift"] == pytest.approx(0.26)
    assert sp_only["total_satisfaction_lift"] > fq_only["total_satisfaction_lift"] > ss_only["total_satisfaction_lift"]
    assert len(STRUCTURAL_PATHS_STATA) == 4

    with pytest.raises(ValueError):
        simulate_satisfaction_uplift(3.0, 0.0, 0.0, 0.0)


def test_sanitization_no_stata_license_classmates_or_raw_files() -> None:
    for ext in ("*.csv", "*.xlsx", "*.dta", "*.stsem", "*.exe"):
        assert list(REPO_ROOT.rglob(ext)) == []
    forbidden = ["1062241595", "Sritama", "Karmakar", "1062242218", "Dhruv", "lic4375", "C:\\Users\\"]
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".md", ".ipynb"} and p.name != "test_sem_model.py":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in forbidden:
                assert tok not in txt, f"Forbidden token '{tok}' found in {p}"
