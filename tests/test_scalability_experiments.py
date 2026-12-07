import json
import unittest

from scripts.scalability_experiments import (
    ALGORITHMS,
    LENGTHS_2D,
    LENGTHS_3D,
    _cases,
    _run_one,
    _run_3d,
)


class ScalabilityExperimentTests(unittest.TestCase):
    def test_required_length_grids_and_composition_cases_are_present(self):
        self.assertEqual(LENGTHS_2D, (8, 12, 16, 20, 30, 50, 75, 100, 150, 200))
        self.assertEqual(LENGTHS_3D, (8, 12, 16, 20, 30, 50, 75, 100))
        for dimension in ("2d", "3d"):
            cases = _cases(dimension, (8, 50))
            small = [case for case in cases if case.length == 8]
            large = [case for case in cases if case.length == 50]
            self.assertGreaterEqual(len(small), 4)
            self.assertEqual(len(large), 3)
            self.assertEqual({len(case.hp_sequence) for case in cases}, {8, 50})
            self.assertGreaterEqual(len({case.hp_sequence for case in large}), 3)

    def test_3d_measurement_is_valid_reproducible_and_budgeted(self):
        case = _cases("3d", (8,))[0]
        first = _run_3d(case, ALGORITHMS[1], 1, 1101, 20)
        second = _run_3d(case, ALGORITHMS[1], 1, 1101, 20)
        self.assertEqual(first["status"], "completed")
        self.assertTrue(first["valid_best_structure"])
        self.assertEqual(first["best_energy"], second["best_energy"])
        self.assertEqual(first["energy_evaluations"], 20)
        self.assertLessEqual(first["energy_evaluations"], first["energy_budget_limit"])
        self.assertGreaterEqual(first["peak_memory_bytes"], 0)
        self.assertEqual(
            first["generated_candidates"],
            first["valid_candidates"] + first["invalid_candidates"],
        )
        self.assertEqual(first["duplicate_candidates"] + first["explored_candidates"], 20)
        self.assertEqual(
            first["eliminated_candidates"],
            first["collision_rejected_candidates"] + first["duplicate_candidates"],
        )
        convergence = json.loads(first["convergence_json"])
        self.assertEqual(convergence, json.loads(second["convergence_json"]))
        self.assertEqual(convergence["energy_evaluations_history"], list(range(1, 21)))
        energies = convergence["best_energy_history"]
        self.assertEqual(energies[-1], first["best_energy"])
        self.assertEqual(first["convergence_evaluations_to_best"], energies.index(first["best_energy"]) + 1)

    def test_long_sequences_keep_valid_structures_and_memory_measurements(self):
        case_2d = _cases("2d", (100,))[0]
        result_2d = _run_one(case_2d, "genetic_algorithm", 1, 1101, 20, 20)
        self.assertEqual(result_2d["protein_length"], 100)
        self.assertEqual(result_2d["status"], "completed")
        self.assertTrue(result_2d["valid_best_structure"])
        self.assertLessEqual(result_2d["energy_evaluations"], 20)
        self.assertGreaterEqual(result_2d["peak_memory_bytes"], 0)

        case_3d = _cases("3d", (100,))[0]
        result_3d = _run_3d(case_3d, "genetic_algorithm", 1, 1101, 20)
        self.assertEqual(result_3d["protein_length"], 100)
        self.assertTrue(result_3d["valid_best_structure"])
        self.assertLessEqual(result_3d["energy_evaluations"], 20)
        self.assertGreaterEqual(result_3d["peak_memory_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
