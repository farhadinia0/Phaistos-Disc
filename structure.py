"""Explore ordered sign patterns and compare them with simple randomized null models."""

import random
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

from disc import Group, Signs, sign_name, show_group, show_signs, split_faces
from disc import unique_sign_sequences


def census(groups: list[Group]) -> dict:
    def summarize(items: list[Group]) -> dict:
        signs = [sign for group in items for sign in group.signs]
        known = [sign for sign in signs if sign is not None]
        return {
            "groups": len(items),
            "positions": len(signs),
            "identified_signs": len(known),
            "distinct_signs": len(set(known)),
            "oblique_strokes": sum(group.stroke for group in items),
            "distinct_group_forms": len(unique_sign_sequences(items)),
            "group_lengths": dict(sorted(Counter(len(group.signs) for group in items).items())),
        }

    return {
        "all": summarize(groups),
        "faces": {face: summarize(items) for face, items in split_faces(groups).items()},
        "damage": [group.label for group in groups if not group.intact],
    }


def positions(sequences: list[Signs]) -> tuple[Counter, Counter, Counter]:
    totals = Counter(sign for seq in sequences for sign in seq if sign is not None)
    initial = Counter(seq[0] for seq in sequences if seq[0] is not None)
    final = Counter(seq[-1] for seq in sequences if seq[-1] is not None)
    return totals, initial, final


def sign_statistics(groups: list[Group]) -> list[dict]:
    totals, initial, final = positions([group.signs for group in groups])
    by_face: dict[str, Counter] = {}
    for face, items in split_faces(groups).items():
        by_face[face], _, _ = positions([group.signs for group in items])
    return [
        {
            "sign": sign,
            "name": sign_name(sign),
            "total": totals[sign],
            "initial": initial[sign],
            "final": final[sign],
            "by_face": {face: counts[sign] for face, counts in by_face.items()},
        }
        for sign in sorted(totals)
    ]


def bigram_prefixes(sequences: list[Signs]) -> Counter:
    return Counter(
        seq[:2] for seq in sequences if len(seq) >= 2 and None not in seq[:2]
    )


def position_metrics(sequences: list[Signs]) -> dict[str, int]:
    totals, initial, final = positions(sequences)
    return {
        "largest_exclusively_initial_sign_count": max(
            (count for sign, count in totals.items() if initial[sign] == count),
            default=0,
        ),
        "largest_exclusively_final_sign_count": max(
            (count for sign, count in totals.items() if final[sign] == count),
            default=0,
        ),
        "most_common_initial_bigram_count": max(
            bigram_prefixes(sequences).values(), default=0
        ),
    }


def shuffle_known(sequence: Signs, rng: random.Random) -> Signs:
    known = [sign for sign in sequence if sign is not None]
    rng.shuffle(known)
    shuffled = iter(known)
    return tuple(None if sign is None else next(shuffled) for sign in sequence)


def null_summary(observed: int, simulated: list[int], tail: str = "upper") -> dict:
    if tail == "upper":
        hits = sum(value >= observed for value in simulated)
    else:
        hits = sum(value <= observed for value in simulated)
    return {
        "observed": observed,
        "null_mean": round(sum(simulated) / len(simulated), 6),
        "null_min": min(simulated),
        "null_max": max(simulated),
        "tail": tail,
        "as_or_more_extreme": hits,
        "draws": len(simulated),
        "monte_carlo_p": (hits + 1) / (len(simulated) + 1),
    }


def position_test(groups: list[Group], draws: int, rng: random.Random) -> dict:
    # Exact repeated group forms are collapsed here so a repeated phrase
    # cannot manufacture several nominally independent position observations.
    sequences = unique_sign_sequences(groups)
    observed = position_metrics(sequences)
    results: dict[str, list[int]] = {metric: [] for metric in observed}
    for _ in range(draws):
        shuffled = [shuffle_known(seq, rng) for seq in sequences]
        for metric, value in position_metrics(shuffled).items():
            results[metric].append(value)
    return {
        "distinct_group_forms": len(sequences),
        "null": "Permute readable signs within each distinct stamped form, leaving damage fixed.",
        "metrics": {
            label: null_summary(value, results[label])
            for label, value in observed.items()
        },
    }


def poisson_binomial_tail(probabilities: list[float], at_least: int) -> float:
    """Probability of at least k successes in independent Bernoulli trials."""
    distribution = [1.0]
    for probability in probabilities:
        updated = [0.0] * (len(distribution) + 1)
        for successes, mass in enumerate(distribution):
            updated[successes] += mass * (1 - probability)
            updated[successes + 1] += mass * probability
        distribution = updated
    return sum(distribution[at_least:])


def cross_face_test(groups: list[Group]) -> dict | None:
    faces = split_faces(groups)
    if "A" not in faces or "B" not in faces:
        return None
    source = unique_sign_sequences(faces["A"])
    target = unique_sign_sequences(faces["B"])
    totals, initial, _ = positions(source)
    eligible = [sign for sign in totals if initial[sign] == totals[sign]]
    if not eligible:
        return None
    # Select a sign using face A alone; resolve ties by Evans number.
    selected = min(eligible, key=lambda sign: (-totals[sign], sign))
    relevant = [seq for seq in target if selected in seq]
    probabilities = [
        seq.count(selected) / sum(sign is not None for sign in seq)
        if seq[0] is not None
        else 0.0
        for seq in relevant
    ]
    hits = sum(seq[0] == selected for seq in relevant)
    return {
        "sign": selected,
        "source_distinct_forms_with_sign": sum(selected in seq for seq in source),
        "target_distinct_forms_with_sign": len(relevant),
        "target_initial_hits": hits,
        "target_occurrences": sum(seq.count(selected) for seq in relevant),
        "target_groups": [
            group.label for group in faces["B"] if selected in group.signs
        ],
        "target_null_initial_probabilities": probabilities,
        "conditional_tail_probability": (
            poisson_binomial_tail(probabilities, hits) if relevant else None
        ),
    }


def group_repeats(groups: list[Group]) -> list[dict]:
    forms: dict[tuple, list[Group]] = defaultdict(list)
    for group in groups:
        if group.intact:
            forms[group.key].append(group)
    repeated = [items for items in forms.values() if len(items) > 1]
    repeated.sort(key=lambda items: -len(items))
    return [
        {
            "signs": show_group(items[0]),
            "locations": [group.label for group in items],
        }
        for items in repeated
    ]


def repeated_windows(groups: list[Group], length: int) -> list[dict]:
    windows: dict[tuple, list[list[Group]]] = defaultdict(list)
    for items in split_faces(groups).values():
        for index in range(len(items) - length + 1):
            window = items[index : index + length]
            if all(group.intact for group in window):
                windows[tuple(group.key for group in window)].append(window)
    return [
        {
            "groups": [show_group(group) for group in occurrences[0]],
            "locations": [[group.label for group in occurrence] for occurrence in occurrences],
        }
        for occurrences in windows.values()
        if len(occurrences) > 1
    ]


def longest_repeated_windows(groups: list[Group]) -> list[dict]:
    longest = []
    for length in range(2, len(groups) + 1):
        matches = repeated_windows(groups, length)
        if not matches:
            break
        longest = matches
    return longest


def trigram_pair_count(face_groups: list[list[tuple]]) -> int:
    counts = Counter(
        tuple(items[index : index + 3])
        for items in face_groups
        for index in range(len(items) - 2)
        if all(None not in signs for signs, _ in items[index : index + 3])
    )
    return sum(comb(count, 2) for count in counts.values())


def sequence_test(groups: list[Group], draws: int, rng: random.Random) -> dict:
    faces = [[group.key for group in items] for items in split_faces(groups).values()]
    observed = trigram_pair_count(faces)
    simulated = []
    for _ in range(draws):
        shuffled = [list(items) for items in faces]
        for items in shuffled:
            rng.shuffle(items)
        simulated.append(trigram_pair_count(shuffled))
    return {
        "null": "Permute entire groups independently on each face, preserving strokes.",
        "matching_trigram_pairs": null_summary(observed, simulated),
    }


def stroke_test(groups: list[Group], draws: int, rng: random.Random) -> dict:
    indexes_by_form: dict[Signs, list[int]] = defaultdict(list)
    indexes_by_face: dict[str, list[int]] = defaultdict(list)
    for index, group in enumerate(groups):
        indexes_by_face[group.face].append(index)
        if group.intact:
            indexes_by_form[group.signs].append(index)
    pairs = [
        pair for indexes in indexes_by_form.values() for pair in combinations(indexes, 2)
    ]
    strokes = [group.stroke for group in groups]

    def disagreements(flags: list[bool]) -> int:
        return sum(flags[left] != flags[right] for left, right in pairs)

    observed = disagreements(strokes)
    simulated = []
    for _ in range(draws):
        flags = list(strokes)
        for indexes in indexes_by_face.values():
            shuffled = [strokes[index] for index in indexes]
            rng.shuffle(shuffled)
            for index, flag in zip(indexes, shuffled):
                flags[index] = flag
        simulated.append(disagreements(flags))
    return {
        "null": "Reassign oblique strokes among groups separately on each face.",
        "comparable_group_pairs": len(pairs),
        "discordant_pairs": null_summary(observed, simulated, tail="lower"),
    }


def shared_cores(groups: list[Group]) -> list[dict]:
    """Find substrings shared by different, fully legible group forms."""
    forms: dict[Signs, list[Group]] = defaultdict(list)
    for group in groups:
        if group.intact:
            forms[group.signs].append(group)
    core_forms: dict[Signs, set[Signs]] = defaultdict(set)
    for signs in forms:
        for start in range(len(signs) - 1):
            for end in range(start + 2, len(signs) + 1):
                core_forms[signs[start:end]].add(signs)

    # For 2-sign cores require at least three different forms. Longer cores
    # are eligible with two. Suppress a shorter core if the same forms share
    # a longer one containing it.
    candidates = [
        (core, containing)
        for core, containing in core_forms.items()
        if len(containing) >= (3 if len(core) == 2 else 2)
    ]
    candidates.sort(key=lambda item: (-len(item[1]), -len(item[0]), item[0]))
    results = []
    for core, containing in candidates:
        redundant = any(
            len(other) > len(core)
            and other_forms == containing
            and any(
                other[i : i + len(core)] == core
                for i in range(len(other) - len(core) + 1)
            )
            for other, other_forms in candidates
        )
        if redundant:
            continue
        results.append(
            {
                "core": show_signs(core),
                "distinct_forms": len(containing),
                "forms": [
                    {
                        "signs": show_signs(form),
                        "locations": [group.label for group in forms[form]],
                    }
                    for form in sorted(containing)
                ],
            }
        )
    return results


def edge_alternations(groups: list[Group], edge: str) -> list[dict]:
    """Find the same one-sign alternation on multiple otherwise identical forms."""
    stems: dict[Signs, dict[int, list[str]]] = defaultdict(lambda: defaultdict(list))
    for group in groups:
        if not group.intact or len(group.signs) < 3:
            continue
        if edge == "final":
            stem, sign = group.signs[:-1], group.signs[-1]
        else:
            stem, sign = group.signs[1:], group.signs[0]
        stems[stem][sign].append(group.label)
    alternatives: dict[tuple[int, int], list[dict]] = defaultdict(list)
    for stem, endings in stems.items():
        for pair in combinations(sorted(endings), 2):
            alternatives[pair].append(
                {
                    "shared_signs": show_signs(stem),
                    "locations": {f"{sign:02d}": endings[sign] for sign in pair},
                }
            )
    return [
        {"alternative_signs": show_signs(pair), "shared_forms": forms}
        for pair, forms in alternatives.items()
        if len(forms) >= 2
    ]


def opening_marker_profile(groups: list[Group]) -> dict:
    """Describe the observed contexts of signs 02 and 12."""
    profiles = {}
    for face, items in split_faces(groups).items():
        profiles[face] = {
            "02_initial": [g.label for g in items if g.signs[0] == 2],
            "02_12_initial": [g.label for g in items if g.signs[:2] == (2, 12)],
            "12_final": [g.label for g in items if g.signs[-1] == 12],
            "12_other": [
                {"group": group.label, "position": index + 1}
                for group in items
                for index, sign in enumerate(group.signs)
                if sign == 12
                and index != len(group.signs) - 1
                and not (index == 1 and group.signs[0] == 2)
            ],
        }
    return profiles


def analyze_structure(groups: list[Group], draws: int, seed: int) -> dict:
    if draws < 1:
        raise ValueError("draws must be at least one")
    all_sequences = [group.signs for group in groups]
    unique = unique_sign_sequences(groups)
    prefixes = bigram_prefixes(all_sequences)
    unique_prefixes = bigram_prefixes(unique)
    return {
        "census": census(groups),
        "signs": sign_statistics(groups),
        "initial_bigrams": [
            {
                "signs": show_signs(prefix),
                "occurrences": count,
                "distinct_group_forms": unique_prefixes[prefix],
            }
            for prefix, count in prefixes.most_common()
        ],
        "group_repeats": group_repeats(groups),
        "repeated_three_group_runs": repeated_windows(groups, 3),
        "longest_repeated_runs": longest_repeated_windows(groups),
        "shared_cores": shared_cores(groups),
        "edge_alternations": {
            edge: edge_alternations(groups, edge) for edge in ("initial", "final")
        },
        "opening_marker_profile": opening_marker_profile(groups),
        "position_test": position_test(groups, draws, random.Random(seed)),
        "cross_face_test": cross_face_test(groups),
        "sequence_test": sequence_test(groups, draws, random.Random(seed + 1)),
        "stroke_test": stroke_test(groups, draws, random.Random(seed + 2)),
    }
