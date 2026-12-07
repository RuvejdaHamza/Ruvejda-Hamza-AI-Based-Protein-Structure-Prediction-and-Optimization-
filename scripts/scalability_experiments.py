"""Scalability study for the 2D and 3D HP lattice optimizers.

Run a quick pilot with ``py -m scripts.scalability_experiments --pilot``
and the full requested grid with ``py -m scripts.scalability_experiments``.
The full study appends one raw CSV per run and writes aggregate CSVs/plots.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
import tracemalloc
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hp_folding.experiment_runner import (  # noqa: E402
    DEFAULT_ROOT_SEEDS,
    ExperimentCase,
    _run_one,
)
from hp_folding.optimizer_3d import (  # noqa: E402
    calculate_energy_3d,
    run_3d_algorithm,
    validate_structure_3d,
)
from hp_folding.search_space import theoretical_saw_upper_bound  # noqa: E402

LENGTHS_2D = (8, 12, 16, 20, 30, 50, 75, 100, 150, 200)
LENGTHS_3D = (8, 12, 16, 20, 30, 50, 75, 100)
ALGORITHMS = ("simulated_annealing", "genetic_algorithm", "hybrid_ga_sa")
AA_FRAGMENTS = {
    "HBB_P68871": "MVHLTPEEKSAVTALWGKVNVDEVGGEALG",
    "INS_P01308": "MALWMRLLPLLALLALWGPDPAAAFVNQHL",
    "LYZ_P61626": "MKALIVLGLVLLSVTVQGKVFERCELARTL",
    "CYCS_P99999": "MGDVEKGKKIFIMKCSQCHTVEKGGKHKTG",
}
OUT = ROOT / "results" / "scalability"


def _cases(dimension: str, lengths: tuple[int, ...]) -> list[ExperimentCase]:
    cases = []
    for length in lengths:
        synthetic = {
            "synthetic_H70_block": "H" * math.ceil(.7 * length) + "P" * (length - math.ceil(.7 * length)),
            "synthetic_P70_block": "P" * math.ceil(.7 * length) + "H" * (length - math.ceil(.7 * length)),
            "synthetic_alternating": ("HP" * ((length + 1) // 2))[:length],
        }
        for name, hp in synthetic.items():
            cases.append(ExperimentCase(
                case_id=f"{dimension}_{name}_N{length}", length=length,
                sequence=hp, hp_sequence=hp, sequence_type="synthetic_hp",
                source=name,
            ))
        for name, fragment in AA_FRAGMENTS.items():
            if length <= len(fragment):
                from hp_folding.sequence_processing import process_sequence
                processed = process_sequence(fragment[:length])
                cases.append(ExperimentCase(
                    case_id=f"{dimension}_real_{name}_N{length}", length=length,
                    sequence=processed.amino_acid_sequence,
                    hp_sequence=processed.hp_sequence,
                    sequence_type="real_amino_acid",
                    source=f"UniProtKB:{name.split('_')[-1]}",
                ))
    return cases


def _run_3d(case: ExperimentCase, algorithm: str, replicate: int,
            root_seed: int, budget: int) -> dict[str, object]:
    seed = random.Random(f"{root_seed}:{case.case_id}:{algorithm}:{replicate}").getrandbits(32)
    aliases = {"simulated_annealing": "sa", "genetic_algorithm": "ga", "hybrid_ga_sa": "hybrid"}
    if tracemalloc.is_tracing():
        raise RuntimeError("Stop existing tracemalloc before a measured 3D run")
    tracemalloc.start()
    started = time.perf_counter()
    try:
        result = run_3d_algorithm(aliases[algorithm], case.hp_sequence,
                                  max_evaluations=budget, seed=seed)
        _, peak = tracemalloc.get_traced_memory()
    finally:
        runtime = time.perf_counter() - started
        tracemalloc.stop()
    valid = validate_structure_3d(result.structure, expected_length=case.length)
    recomputed = calculate_energy_3d(case.hp_sequence, result.structure)
    if not valid or not math.isclose(recomputed, result.best_energy, abs_tol=1e-12):
        raise RuntimeError(f"Invalid or inconsistent 3D result for {case.case_id}")
    saw_log = (0.0 if case.length == 1 else
               math.log10(6) + (case.length - 2) * math.log10(5))
    explored = result.unique_energy_evaluations
    eliminated = result.invalid_candidates + result.duplicate_candidates
    fraction_log = math.log10(explored) - saw_log if explored else None
    return {
        "dimension": 3, "case_id": case.case_id, "protein_length": case.length,
        "sequence_type": case.sequence_type, "source": case.source,
        "sequence": case.sequence, "hp_sequence": case.hp_sequence,
        "algorithm": algorithm, "replicate": replicate, "root_seed": root_seed,
        "random_seed": seed, "status": "completed", "valid_best_structure": valid,
        "initial_energy": result.best_energy_history[0], "final_energy": result.final_energy,
        "best_energy": result.best_energy,
        "normalized_best_energy_per_residue": result.best_energy / case.length,
        "energy_evaluations": result.energy_evaluations,
        "energy_budget_limit": budget, "energy_budget_used": result.energy_evaluations,
        "generated_candidates": result.generated_candidates,
        "valid_candidates": result.valid_candidates,
        "invalid_candidates": result.invalid_candidates,
        "collision_rejected_candidates": result.invalid_candidates,
        "duplicate_candidates": result.duplicate_candidates, "pruned_candidates": None,
        "eliminated_candidates": eliminated,
        "eliminated_fraction": eliminated / result.generated_candidates,
        "explored_candidates": explored,
        "theoretical_saw_upper_bound": (1 if case.length == 1 else 6 * 5 ** (case.length - 2)),
        "log10_theoretical_saw_upper_bound": saw_log,
        "log10_explored_fraction": fraction_log,
        "explored_fraction": 10 ** fraction_log if fraction_log is not None and fraction_log > -323 else 0.0 if fraction_log is not None else None,
        "convergence_json": json.dumps({
            "best_energy_history": result.best_energy_history,
            "energy_evaluations_history": list(range(1, result.energy_evaluations + 1)),
        }),
        "convergence_evaluations_to_best": result.best_energy_history.index(result.best_energy) + 1,
        "runtime_seconds": runtime,
        "peak_memory_bytes": peak,
    }


def _plot(summary: pd.DataFrame, output: Path) -> None:
    plots = output / "plots"
    plots.mkdir(parents=True, exist_ok=True)
    by_length = summary.groupby(
        ["dimension", "protein_length", "algorithm"], as_index=False
    ).agg(
        median_runtime_seconds=("runtime_seconds_median", "median"),
        median_peak_memory_bytes=("peak_memory_bytes_median", "median"),
        mean_best_energy=("best_energy_mean", "mean"),
        mean_explored_candidates=("mean_explored_candidates", "mean"),
        mean_eliminated_fraction=("eliminated_fraction_mean", "mean"),
        valid_candidate_rate=("valid_candidate_rate", "mean"),
    )
    metrics = (
        ("median_runtime_seconds", "Execution time", "seconds", "runtime_vs_length.png"),
        ("median_peak_memory_bytes", "Peak traced memory", "bytes", "memory_vs_length.png"),
        ("mean_best_energy", "Mean best HP energy", "energy", "energy_vs_length.png"),
        ("mean_explored_candidates", "Distinct conformations evaluated", "conformations", "explored_vs_length.png"),
        ("mean_eliminated_fraction", "Candidates filtered or scored from cache", "fraction of generated candidates", "eliminated_fraction_vs_length.png"),
    )
    for column, title, ylabel, filename in metrics:
        fig, ax = plt.subplots(figsize=(9, 5.5))
        for (dimension, algorithm), rows in by_length.groupby(["dimension", "algorithm"]):
            rows = rows.sort_values("protein_length")
            ax.plot(rows.protein_length, rows[column], marker="o",
                    label=f"{dimension}D {algorithm}")
        ax.set(title=title, xlabel="Sequence length", ylabel=ylabel)
        ax.grid(True, alpha=.25)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(plots / filename, dpi=180)
        plt.close(fig)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for (dimension, algorithm), rows in by_length.groupby(["dimension", "algorithm"]):
        rows = rows.sort_values("protein_length")
        ax.plot(rows.protein_length, rows.valid_candidate_rate, marker="o",
                label=f"{dimension}D {algorithm}")
    ax.set(title="Candidate validity rate", xlabel="Sequence length", ylabel="Valid / generated")
    ax.set_ylim(0, 1)
    ax.grid(True, alpha=.25)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(plots / "validity_rate_vs_length.png", dpi=180)
    plt.close(fig)


def _write_convergence(runs: pd.DataFrame, output: Path) -> None:
    rows = []
    for run in runs.itertuples(index=False):
        if not isinstance(run.convergence_json, str):
            continue
        data = json.loads(run.convergence_json)
        energies = data.get("best_energy_history", [])
        evaluations = data.get("energy_evaluations_history", [])
        rows.extend({
            "dimension": run.dimension, "algorithm": run.algorithm,
            "case_id": run.case_id, "replicate": run.replicate,
            "energy_evaluation": int(count), "best_energy": float(energy),
        } for count, energy in zip(evaluations, energies))
    if not rows:
        return
    convergence = pd.DataFrame(rows)
    convergence.to_csv(output / "convergence_runs.csv", index=False, encoding="utf-8")
    grid = []
    for _, history in convergence.groupby(["dimension", "algorithm", "case_id", "replicate"]):
        history = history.drop_duplicates("energy_evaluation", keep="last").set_index("energy_evaluation")
        grid.append(history.reindex(range(history.index.min(), runs.energy_budget_limit.max() + 1)).ffill())
    aligned = pd.concat(grid).reset_index(names="energy_evaluation")
    aligned["dimension"] = aligned["dimension"].astype(int)
    group_keys = ["dimension", "algorithm"]
    cohort_sizes = (
        convergence.drop_duplicates([*group_keys, "case_id", "replicate"])
        .groupby(group_keys).size().rename("cohort_size")
    )
    mean_curve = (
        aligned.groupby([*group_keys, "energy_evaluation"], as_index=False)
        .best_energy.agg(["mean", "size"])
        .rename(columns={"mean": "best_energy", "size": "run_count"})
        .merge(cohort_sizes.reset_index(), on=group_keys)
    )
    mean_curve = mean_curve[mean_curve.run_count.eq(mean_curve.cohort_size)]
    mean_curve.to_csv(output / "convergence_summary.csv", index=False, encoding="utf-8")
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for (dimension, algorithm), values in mean_curve.groupby(group_keys):
        ax.plot(values.energy_evaluation, values.best_energy, label=f"{dimension}D {algorithm}")
    ax.set(title="Convergence (mean best-so-far energy)",
           xlabel="Objective evaluations", ylabel="Best energy")
    ax.grid(True, alpha=.25)
    ax.legend()
    fig.tight_layout()
    dimensions = sorted(mean_curve.dimension.unique())
    suffix = "_".join(f"{dimension}d" for dimension in dimensions)
    fig.savefig(output / "plots" / f"convergence_{suffix}.png", dpi=180)
    plt.close(fig)


def _write_paired_comparison(runs: pd.DataFrame, output: Path) -> None:
    keys = ["protein_length", "sequence_type", "source", "sequence", "hp_sequence",
            "algorithm", "replicate", "root_seed", "energy_budget_limit"]
    metrics = ["case_id", "status", "valid_best_structure", "best_energy",
               "energy_evaluations", "convergence_evaluations_to_best",
               "runtime_seconds", "peak_memory_bytes"]
    paired = runs.loc[runs.dimension.eq(2), keys + metrics].merge(
        runs.loc[runs.dimension.eq(3), keys + metrics],
        how="outer", on=keys, suffixes=("_2d", "_3d"), validate="one_to_one",
        indicator=True,
    )
    if not paired["_merge"].eq("both").all():
        raise RuntimeError("The 2D and 3D experiments did not cover the same cases")
    paired = paired.drop(columns="_merge")
    paired["best_energy_3d_minus_2d"] = paired.best_energy_3d - paired.best_energy_2d
    paired.to_csv(output / "paired_comparison.csv", index=False, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", action="store_true", help="Run a 1-replicate pilot on representative lengths")
    parser.add_argument("--budget", type=int, default=200)
    parser.add_argument("--replicates", type=int, default=10)
    parser.add_argument("--dimension", choices=("2", "3", "both"), default="both")
    parser.add_argument("--lengths", help="Optional comma-separated lengths for the selected dimension")
    parser.add_argument("--output-dir", type=Path, default=OUT)
    args = parser.parse_args()
    if args.budget < 20 or args.replicates < 1:
        parser.error("--budget must be >=20 and --replicates >=1")
    lengths_2d = (8, 50, 100, 200) if args.pilot else LENGTHS_2D
    lengths_3d = (8, 50, 100) if args.pilot else LENGTHS_3D
    if args.lengths:
        try:
            requested_lengths = tuple(int(item) for item in args.lengths.split(","))
        except ValueError:
            parser.error("--lengths must be comma-separated positive integers")
        if not requested_lengths or any(length < 1 for length in requested_lengths):
            parser.error("--lengths must contain positive integers")
        if args.dimension == "2":
            if any(length not in LENGTHS_2D for length in requested_lengths):
                parser.error(f"2D lengths must come from {LENGTHS_2D}")
            lengths_2d = requested_lengths
        elif args.dimension == "3":
            if any(length not in LENGTHS_3D for length in requested_lengths):
                parser.error(f"3D lengths must come from {LENGTHS_3D}")
            lengths_3d = requested_lengths
        else:
            if any(length not in LENGTHS_3D for length in requested_lengths):
                parser.error(f"Shared lengths must come from {LENGTHS_3D}")
            lengths_2d = lengths_3d = requested_lengths
    repetitions = 1 if args.pilot else args.replicates
    records: list[dict[str, object]] = []
    run_index = 0
    dimensions = (2, 3) if args.dimension == "both" else (int(args.dimension),)
    for dimension in dimensions:
        cases = _cases(f"{dimension}d", lengths_2d if dimension == 2 else lengths_3d)
        for case in cases:
            for replicate in range(1, repetitions + 1):
                root_seed = DEFAULT_ROOT_SEEDS[(replicate - 1) % len(DEFAULT_ROOT_SEEDS)]
                for algorithm in ALGORITHMS:
                    run_index += 1
                    print(f"[{run_index}] {dimension}D {case.case_id} {algorithm} replicate={replicate}", flush=True)
                    if dimension == 2:
                        row = _run_one(case, algorithm, replicate, root_seed,
                                       args.budget, 20)
                        row.update(dimension=2,
                                   normalized_best_energy_per_residue=(row["best_energy"] / case.length if row.get("best_energy") is not None else None))
                    else:
                        row = _run_3d(case, algorithm, replicate, root_seed, args.budget)
                    records.append(row)
                    args.output_dir.mkdir(parents=True, exist_ok=True)
                    pd.DataFrame.from_records(records).to_csv(
                        args.output_dir / "runs.csv", index=False, encoding="utf-8")
    runs = pd.DataFrame.from_records(records)
    numeric = ["best_energy", "normalized_best_energy_per_residue", "final_energy",
               "runtime_seconds", "peak_memory_bytes", "energy_evaluations",
               "generated_candidates", "valid_candidates", "invalid_candidates",
               "explored_candidates", "eliminated_fraction"]
    group = runs.groupby(["dimension", "protein_length", "case_id", "algorithm"], dropna=False)
    summary = group[numeric].agg(["mean", "median", "std", "min", "max"])
    summary.columns = [f"{metric}_{stat}" for metric, stat in summary.columns]
    summary = summary.reset_index()
    candidate_totals = group[["generated_candidates", "valid_candidates", "invalid_candidates"]].sum(min_count=1)
    candidate_totals["valid_candidate_rate"] = candidate_totals.valid_candidates / candidate_totals.generated_candidates
    summary = summary.merge(candidate_totals["valid_candidate_rate"].reset_index(),
                            on=["dimension", "protein_length", "case_id", "algorithm"], how="left")
    summary["mean_explored_candidates"] = summary["explored_candidates_mean"]
    summary["median_runtime_seconds"] = summary["runtime_seconds_median"]
    summary["median_peak_memory_bytes"] = summary["peak_memory_bytes_median"]
    summary["mean_best_energy"] = summary["best_energy_mean"]
    summary.to_csv(args.output_dir / "summary.csv", index=False, encoding="utf-8")
    _plot(summary, args.output_dir)
    _write_convergence(runs, args.output_dir)
    if args.dimension == "both" and lengths_2d == lengths_3d:
        _write_paired_comparison(runs, args.output_dir)
    mode = "pilot" if args.pilot else "full"
    (args.output_dir / "run_metadata.json").write_text(json.dumps({
        "mode": mode, "dimensions": {"2d": list(lengths_2d), "3d": list(lengths_3d)},
        "selected_dimension": args.dimension,
        "replicates": repetitions, "energy_budget": args.budget,
        "sequences_per_length": "three synthetic compositions; up to four documented UniProt fragments through length 30",
        "note": "In 3D, explored_candidates counts distinct cubic symmetry classes scored, duplicate_candidates counts cache hits, and eliminated_fraction includes collision rejections and cache hits among generated candidates. Budget and convergence count all requests, including cache hits. Convergence averages use the full cohort from its first shared checkpoint and carry the last observed incumbent forward between or after recorded evaluations."
    }, indent=2), encoding="utf-8")
    print(f"Saved {len(runs)} measured runs to {args.output_dir}")


if __name__ == "__main__":
    main()
