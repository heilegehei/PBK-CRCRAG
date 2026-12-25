import csv
from pathlib import Path
from typing import Dict, List, Sequence, Tuple
import numpy as np
from scipy.stats import wilcoxon


def patient_clustered_bootstrap_ci(
    patient_to_values: Dict[str, Sequence[float]],
    n_resamples: int = 2000,
    seed: int = 42,
) -> Tuple[float, float, float]:
    rng = np.random.default_rng(seed)
    pids = sorted(patient_to_values.keys())
    all_vals = [v for p in pids for v in patient_to_values[p]]
    point_est = float(np.mean(all_vals))
    boot_means = np.empty(n_resamples, dtype=float)
    n_p = len(pids)
    for b in range(n_resamples):
        sampled = rng.integers(0, n_p, size=n_p)
        vals = [v for idx in sampled for v in patient_to_values[pids[idx]]]
        boot_means[b] = float(np.mean(vals))
    lo, hi = np.percentile(boot_means, [2.5, 97.5])
    return (point_est, float(lo), float(hi))


def holm_bonferroni_adjust(p_values: Sequence[float]) -> List[float]:
    m = len(p_values)
    indexed = sorted(enumerate(p_values), key=lambda x: x[1])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, (orig_idx, p) in enumerate(indexed):
        val = min(1.0, p * (m - rank))
        running_max = max(running_max, val)
        adjusted[orig_idx] = running_max
    return adjusted


def patient_paired_wilcoxon(
    arm_a: Dict[str, Sequence[float]],
    arm_b: Dict[str, Sequence[float]],
) -> Tuple[float, float]:
    common = sorted(set(arm_a.keys()) & set(arm_b.keys()))
    xa = np.array([float(np.mean(arm_a[p])) for p in common])
    xb = np.array([float(np.mean(arm_b[p])) for p in common])
    diff = xa - xb
    diff = diff[np.abs(diff) > 1e-12]
    if len(diff) == 0:
        return (0.0, 1.0)
    stat = wilcoxon(diff, alternative='two-sided')
    return (float(np.mean(xa - xb)), float(stat.pvalue))


def verify_summary_tables(results_dir: Path) -> None:
    expected = [
        'internal_cv5_summary.csv',
        'heldout_validation_summary.csv',
        'controlled_ablations_summary.csv',
        'formulary_prevalence_shifts.csv',
    ]
    for fn in expected:
        p = results_dir / fn
        with open(p, encoding='utf-8') as fh:
            rows = list(csv.reader(fh))
        print(f'[VERIFIED] {fn}: {len(rows) - 1} rows x {len(rows[0])} cols')


if __name__ == '__main__':
    verify_summary_tables(Path(__file__).resolve().parent.parent / 'results_summary')
