import random
import unittest
from collections import Counter

from analyze import analyze
from cribs import analyze_cribs, extend_mapping, match_formula
from disc import Group, load_groups
from structure import (
    census,
    cross_face_test,
    edge_alternations,
    longest_repeated_windows,
    opening_marker_profile,
    shuffle_known,
    sign_statistics,
    stroke_test,
)


class DiscTests(unittest.TestCase):
    def setUp(self):
        self.groups = load_groups()

    def test_census_preserves_damage_and_strokes(self):
        counts = census(self.groups)
        self.assertEqual(counts["all"]["groups"], 61)
        self.assertEqual(counts["all"]["positions"], 242)
        self.assertEqual(counts["all"]["identified_signs"], 241)
        self.assertEqual(counts["all"]["distinct_signs"], 45)
        self.assertEqual(counts["all"]["oblique_strokes"], 18)
        self.assertEqual(counts["damage"], ["A8"])
        self.assertEqual(counts["faces"]["A"]["positions"], 123)
        self.assertEqual(counts["faces"]["B"]["positions"], 119)
        by_label = {group.label: group for group in self.groups}
        self.assertIsNone(by_label["A8"].signs[-1])
        self.assertEqual(by_label["A14"].turn_after, 0)
        self.assertEqual(by_label["B13"].turn_after, 1)

    def test_prefix_patterns_and_cross_face_prediction(self):
        signs = {entry["sign"]: entry for entry in sign_statistics(self.groups)}
        self.assertEqual(signs[2]["total"], 19)
        self.assertEqual(signs[2]["initial"], 19)
        profile = opening_marker_profile(self.groups)
        self.assertEqual(len(profile["A"]["02_12_initial"]), 12)
        self.assertEqual(len(profile["B"]["02_12_initial"]), 1)
        self.assertEqual(profile["A"]["12_other"] + profile["B"]["12_other"], [])
        test = cross_face_test(self.groups)
        self.assertEqual(test["sign"], 2)
        self.assertEqual(test["target_initial_hits"], 5)
        self.assertAlmostEqual(test["conditional_tail_probability"], 0.000625)

    def test_repeated_three_group_passage(self):
        longest = longest_repeated_windows(self.groups)
        self.assertEqual(len(longest), 1)
        self.assertEqual(
            longest[0]["locations"], [["A14", "A15", "A16"], ["A20", "A21", "A22"]]
        )
        self.assertEqual(longest[0]["groups"][-1], "02 12 31 26/")

    def test_shared_ending_alternation(self):
        alternatives = edge_alternations(self.groups, "final")
        pair = next(item for item in alternatives if item["alternative_signs"] == "12 35")
        stems = {item["shared_signs"]: item["locations"] for item in pair["shared_forms"]}
        self.assertEqual(stems["31 26"], {"12": ["A25"], "35": ["A9"]})
        self.assertEqual(stems["27 45 07"], {"12": ["A6"], "35": ["B2"]})

    def test_null_keeps_unknown_slot_and_sign_multiplicities(self):
        original = (2, None, 12, 12, 8)
        shuffled = shuffle_known(original, random.Random(7))
        self.assertIsNone(shuffled[1])
        self.assertEqual(Counter(shuffled), Counter(original))

    def test_stroke_consistency(self):
        result = stroke_test(self.groups, 20, random.Random(1))
        self.assertEqual(result["comparable_group_pairs"], 9)
        self.assertEqual(result["discordant_pairs"]["observed"], 0)

    def test_reproducibility(self):
        self.assertEqual(analyze(10, 123), analyze(10, 123))


class CribTests(unittest.TestCase):
    def test_mapping_respects_repetition_and_existing_values(self):
        original = {1: "a"}
        self.assertEqual(
            extend_mapping((1, 2, 1), ("a", "ta", "a"), original),
            {1: "a", 2: "ta"},
        )
        self.assertEqual(original, {1: "a"})
        self.assertIsNone(extend_mapping((1, 1), ("a", "ta")))
        self.assertIsNone(extend_mapping((1, 2), ("a", "a")))
        self.assertIsNone(extend_mapping((1, None), ("a", "ta")))
        self.assertIsNone(extend_mapping((1, 2), ("ta", "a"), original))

    def test_formula_requires_one_consistent_mapping_and_one_face(self):
        groups = [Group("A1", (1, 2), False), Group("A2", (3, 2), False)]
        self.assertEqual(len(match_formula(groups, ("a-ta", "i-ta"))), 1)
        self.assertEqual(match_formula(groups, ("a-ta", "ta-i")), [])
        groups[1] = Group("B1", (3, 2), False)
        self.assertEqual(match_formula(groups, ("a-ta", "i-ta")), [])

    def test_recalled_formula_fails_literal_match(self):
        results = analyze_cribs(load_groups())
        linear_a = results["linear_a"]
        self.assertEqual(linear_a["forward_contiguous_matches"], [])
        self.assertEqual(linear_a["reverse_contiguous_matches"], [])
        anchor = linear_a["anchor_experiment"]
        self.assertEqual(anchor["shape_compatible_groups"], ["A14", "A20"])
        self.assertEqual(anchor["mapping"]["02"], "a")
        probes = {item["crib"]: item for item in anchor["probes_checked_independently"]}
        self.assertEqual(probes["u-na-ka-na-si"]["shape_compatible_groups"], [])
        self.assertEqual(probes["ja-sa-sa-ra-me"]["anchor_compatible_matches"], [])

    def test_joint_greek_cribs_make_concrete_unfitted_predictions(self):
        linear_b = analyze_cribs(load_groups())["linear_b"]
        probes = linear_b["anchor_experiment"]["probes_checked_independently"]
        poseidon = next(probe for probe in probes if probe["crib"] == "po-se-da-o-ne")
        self.assertEqual([match["group"] for match in poseidon["anchor_compatible_matches"]], ["B28"])
        self.assertEqual(
            linear_b["joint_two_crib_fit"]["unfitted_fully_assigned_groups"],
            {"A9": "ni-ja-da", "A25": "ni-ja-ti"},
        )


if __name__ == "__main__":
    unittest.main()
