"""Hospital Patient Satisfaction CFA & Structural Equation Modeling (SEM) Engine.

Encodes the exact standardized measurement loadings, inter-construct correlations,
and structural path coefficients estimated in Stata 16 SEM (N = 300, Healthcare
SERVQUAL survey), and computes Average Variance Extracted (AVE), Composite
Reliability (CR), Fornell-Larcker discriminant validity, and hospital intervention
uplift simulations.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

STUDY_METADATA: Dict[str, Any] = {
    "title": "Hospital Patient Satisfaction CFA & Structural Equation Model",
    "sample_size": 300,
    "instrument": "SERVQUAL 5-Point Likert Scale (1 = Very Dissatisfied to 5 = Very Satisfied)",
    "outcome_variable": "sat (Overall Patient Satisfaction)",
    "outcome_intercept": 10.0,
    "outcome_residual_var": 0.80,
    "software_origin": "Stata 16 SEM -> Reproducible Python Psychometric & Simulation Engine",
}

# Verified Stata 16 standardized measurement loadings (all >= 0.80 -> strong convergent validity)
MEASUREMENT_MODEL_STATA: List[Dict[str, Any]] = [
    {"construct": "Service Process (SP)", "code": "SP", "indicator": "checkup", "description": "Check-up appointment experience", "loading": 0.86, "intercept": 2.7},
    {"construct": "Service Process (SP)", "code": "SP", "indicator": "wait_time", "description": "Waiting time efficiency", "loading": 0.90, "intercept": 2.7},
    {"construct": "Medical Quality (MQ)", "code": "MQ", "indicator": "doc_quality", "description": "Doctor expertise & care quality", "loading": 0.88, "intercept": 2.9},
    {"construct": "Medical Quality (MQ)", "code": "MQ", "indicator": "diagnosis", "description": "Accuracy of medical diagnosis", "loading": 0.85, "intercept": 2.8},
    {"construct": "Facility Quality (FQ)", "code": "FQ", "indicator": "hygiene", "description": "Hospital cleanliness & hygiene", "loading": 0.87, "intercept": 2.6},
    {"construct": "Facility Quality (FQ)", "code": "FQ", "indicator": "room_quality", "description": "Patient room comfort & upkeep", "loading": 0.89, "intercept": 2.6},
    {"construct": "Support Services (SS)", "code": "SS", "indicator": "friendliness", "description": "Staff empathy & friendliness", "loading": 0.80, "intercept": 2.7},
    {"construct": "Support Services (SS)", "code": "SS", "indicator": "amenities", "description": "Additional hospital amenities", "loading": 0.98, "intercept": 2.7},
]

# Verified Stata 16 direct structural paths onto Overall Patient Satisfaction (sat)
STRUCTURAL_PATHS_STATA: List[Dict[str, Any]] = [
    {"code": "SP", "construct": "Service Process (SP)", "beta": 0.26, "corr_with_sat": 0.2479, "priority_rank": 1, "action_lever": "Digitize appointment scheduling & triage to cut wait times"},
    {"code": "MQ", "construct": "Medical Quality (MQ)", "beta": 0.26, "corr_with_sat": 0.2483, "priority_rank": 1, "action_lever": "Standardize clinical decision support & senior physician consults"},
    {"code": "FQ", "construct": "Facility Quality (FQ)", "beta": 0.20, "corr_with_sat": 0.1875, "priority_rank": 3, "action_lever": "Audit ward sanitation SLA and room maintenance turnaround"},
    {"code": "SS", "construct": "Support Services (SS)", "beta": 0.18, "corr_with_sat": 0.2057, "priority_rank": 4, "action_lever": "Train front-desk empathy and upgrade visitor/patient amenities"},
]

# Verified Stata 16 inter-construct correlations (near-zero values confirm distinct constructs)
CONSTRUCT_CORRELATIONS: Dict[str, Dict[str, float]] = {
    "SP": {"SP": 1.000, "MQ": -0.035, "FQ": -0.010, "SS": 0.160},
    "MQ": {"SP": -0.035, "MQ": 1.000, "FQ": -0.063, "SS": -0.073},
    "FQ": {"SP": -0.010, "MQ": -0.063, "FQ": 1.000, "SS": -0.038},
    "SS": {"SP": 0.160, "MQ": -0.073, "FQ": -0.038, "SS": 1.000},
}


# Compute AVE and Composite Reliability (CR) per latent construct; AVE >= 0.50 and CR >= 0.70 confirm convergent validity and reliability.
def compute_construct_validity() -> List[Dict[str, Any]]:
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    for row in MEASUREMENT_MODEL_STATA:
        grouped.setdefault(row["code"], []).append(row)

    results: List[Dict[str, Any]] = []
    for code, items in grouped.items():
        loadings = [item["loading"] for item in items]
        sq_sum = sum(l * l for l in loadings)
        ave = sq_sum / len(loadings)
        err_sum = sum(max(0.0, 1.0 - l * l) for l in loadings)
        sum_l_sq = sum(loadings) ** 2
        cr = sum_l_sq / (sum_l_sq + err_sum)
        results.append(
            {
                "code": code,
                "construct": items[0]["construct"],
                "n_indicators": len(items),
                "mean_loading": round(sum(loadings) / len(loadings), 3),
                "ave": round(ave, 4),
                "sqrt_ave": round(math.sqrt(ave), 4),
                "composite_reliability": round(cr, 4),
                "convergent_valid": ave >= 0.50 and cr >= 0.70,
            }
        )
    return results


# Check Fornell-Larcker criterion (sqrt(AVE) > max |r| with other constructs); all True confirms discriminant validity across SERVQUAL dimensions.
def compute_fornell_larcker_check() -> List[Dict[str, Any]]:
    validity = compute_construct_validity()
    checks: List[Dict[str, Any]] = []
    for row in validity:
        code = row["code"]
        other_corrs = [abs(v) for k, v in CONSTRUCT_CORRELATIONS[code].items() if k != code]
        max_other_r = max(other_corrs)
        checks.append(
            {
                "code": code,
                "construct": row["construct"],
                "sqrt_ave": row["sqrt_ave"],
                "max_inter_construct_abs_r": round(max_other_r, 4),
                "discriminant_valid": row["sqrt_ave"] > max_other_r,
            }
        )
    return checks


# Simulate expected patient satisfaction lift from targeted SD improvements across the 4 latent levers; SP and MQ yield the highest ROI per unit effort.
def simulate_satisfaction_uplift(
    delta_sp_sd: float = 0.5,
    delta_mq_sd: float = 0.5,
    delta_fq_sd: float = 0.25,
    delta_ss_sd: float = 0.25,
) -> Dict[str, Any]:
    deltas = {"SP": delta_sp_sd, "MQ": delta_mq_sd, "FQ": delta_fq_sd, "SS": delta_ss_sd}
    for code, val in deltas.items():
        if not -2.0 <= val <= 2.0:
            raise ValueError(f"Delta for {code} must be within [-2.0, +2.0] standard deviations.")

    contributions: Dict[str, float] = {}
    total_lift = 0.0
    for path in STRUCTURAL_PATHS_STATA:
        code = path["code"]
        contrib = path["beta"] * deltas[code]
        contributions[code] = round(contrib, 4)
        total_lift += contrib

    baseline_sat = STUDY_METADATA["outcome_intercept"]
    projected_sat = baseline_sat + total_lift
    return {
        "baseline_satisfaction_index": baseline_sat,
        "contributions_by_construct": contributions,
        "total_satisfaction_lift": round(total_lift, 4),
        "projected_satisfaction_index": round(projected_sat, 4),
        "pct_lift_over_baseline": round((total_lift / baseline_sat) * 100.0, 2),
    }


if __name__ == "__main__":
    print("Construct Validity (AVE & CR):", compute_construct_validity())
    print("Fornell-Larcker Discriminant Validity:", compute_fornell_larcker_check())
    print("Sample Uplift (+0.5 SD SP & MQ):", simulate_satisfaction_uplift(0.5, 0.5, 0.0, 0.0))
