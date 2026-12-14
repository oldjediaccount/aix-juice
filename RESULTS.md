# Results (2026-12-14)

All numbers below come from locally executed, receipt-anchored evaluations (PROVEN, not claimed).
Populations are small preregistered subsets; they are NOT official benchmark-conformance scores.

## ARC-AGI-2 protocol-engineering family (pinned 20-task evaluation bank, glm-5.3-class lane)
| Variant | Exact hits | Tokens | Wall (s) | Note |
|---|---|---|---|---|
| v4 body-only baseline | 0/20 | ~120k | ~600 | best-of-passes union also 0 |
| v6 constraint-propagation | 0/20 | 136,740 | 778 | per-row constraint statements |
| v7 hybrid | 0/20 | 335,536 | 1247 | 3 near-solves: 98.9 / 88.0 / 80.8 pct similarity (auxiliary metric, not a hit) |
| v8 in-call | 0/20 | - | - | |
| v9 / v10 streaming | 0/20 | - | - | 0 near-solves |

Family conclusion (revised, isolation-audited): the tested protocol family produced no exact
hits; the residual gap is NOT causally isolated between model capability, extraction defects,
representation limits and protocol effects. An isolation-conformant solver/evaluator instrument
is the preregistered next step.

## Confidence / calibration lanes (3 lanes x 20-item bank x 3 rounds, 540 generation calls each)
| Lane | Root-Brier (unbinned) | Base accuracy | Note |
|---|---|---|---|
| qwen3.5-9b-class | 24.5 - 29.7 pct | 0 - 85 pct rounds | high variance |
| glm-5.3-class | 2.8 - 8.4 pct | 20 - 40 pct | strongest raw-brier |
| deepseek-v4.1-class | 2.8 - 22.4 pct | 75 - 88 pct | first attempt = empty-transport artifact; re-run counted |

Construct label: answer-dependent EMPIRICAL CORRECTNESS PROPENSITY (evaluation-time only).
Verbalised confidence saturated at 99-100 on two of three lanes.

## SAGE micro (30-fact bank)
restricted accuracy 90 pct, ECE 1.3, mean verbal confidence 97.2 (micro scope stated;
over-confidence is the finding, not a calibration success).

## External benchmarks
XAMP campaign matrix: 78 primary cells (13 instruments x 6 configurations) — ALL UNMEASURED
by design until preregistered runs complete. Unmeasured stays unmeasured.
