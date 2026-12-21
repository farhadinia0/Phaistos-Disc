"""Try recalled Aegean syllabic strings as explicit, testable cribs.

The strings below are hypotheses recalled from general knowledge of Linear A
and Linear B. The matching rules assume one sign per syllabic label and a
one-to-one mapping. No phonetic assignments are treated as established.
"""

from disc import Group, Signs, show_signs, sign_text, split_faces


# A conventional Linear A libation-formula sequence, recalled from memory.
# *301 is a sign identifier of uncertain reading, rather than a syllable.
LIBATION_FORMULA = (
    "a-ta-i-*301-wa-ja",
    "ja-sa-sa-ra-me",
    "u-na-ka-na-si",
    "i-pi-na-ma",
    "si-ru-te",
)

# Mycenaean Greek religious vocabulary in conventional Linear B notation.
# These probes do not presume that the corresponding names occur on the disc.
GREEK_TITLE = "po-ti-ni-ja"
GREEK_PROBES = ("a-ta-na-po-ti-ni-ja", "po-se-da-o-ne", "e-re-u-ti-ja")


def extend_mapping(
    signs: Signs, labels: tuple[str, ...], initial: dict[int, str] | None = None
) -> dict[int, str] | None:
    """Extend an injective substitution if equality and length constraints hold."""
    if len(signs) != len(labels) or None in signs:
        return None
    mapping = dict(initial or {})
    inverse = {label: sign for sign, label in mapping.items()}
    if len(inverse) != len(mapping):
        raise ValueError("the initial mapping must be one-to-one")
    for sign, label in zip(signs, labels):
        if sign in mapping and mapping[sign] != label:
            return None
        if label in inverse and inverse[label] != sign:
            return None
        mapping[sign] = label
        inverse[label] = sign
    return mapping


def find_matches(
    groups: list[Group], crib: str, initial: dict[int, str] | None = None
) -> list[tuple[Group, dict[int, str]]]:
    labels = tuple(crib.split("-"))
    matches = []
    for group in groups:
        mapping = extend_mapping(group.signs, labels, initial)
        if mapping is not None:
            matches.append((group, mapping))
    return matches


def match_formula(
    groups: list[Group], formula: tuple[str, ...], reverse: bool = False
) -> list[dict]:
    """Search consecutive groups on either face with one shared mapping."""
    matches = []
    labels = [tuple(word.split("-")) for word in formula]
    for items in split_faces(groups).values():
        if reverse:
            items = list(reversed(items))
        for start in range(len(items) - len(labels) + 1):
            window = items[start : start + len(labels)]
            current = {}
            for group, word in zip(window, labels):
                signs = group.signs[::-1] if reverse else group.signs
                updated = extend_mapping(signs, word, current)
                if updated is None:
                    break
                current = updated
            else:
                matches.append(
                    {
                        "groups": [group.label for group in window],
                        "mapping": printable_mapping(current),
                    }
                )
    return matches


def printable_mapping(mapping: dict[int, str]) -> dict[str, str]:
    return {f"{sign:02d}": label for sign, label in sorted(mapping.items())}


def render_partial(group: Group, mapping: dict[int, str]) -> str:
    labels = [
        mapping.get(sign, f"[{sign_text(sign)}]") for sign in group.signs
    ]
    return "-".join(labels) + ("/" if group.stroke else "")


def evaluate_anchor(
    groups: list[Group], anchor_label: str, crib: str, probes: tuple[str, ...]
) -> dict:
    anchor = next(group for group in groups if group.label == anchor_label)
    mapping = extend_mapping(anchor.signs, tuple(crib.split("-")))
    if mapping is None:
        raise ValueError(f"{crib} cannot be assigned to {anchor_label}")
    free = find_matches(groups, crib)
    probe_results = []
    for probe in probes:
        unconstrained = find_matches(groups, probe)
        anchored = find_matches(groups, probe, mapping)
        probe_results.append(
            {
                "crib": probe,
                "shape_compatible_groups": [group.label for group, _ in unconstrained],
                "anchor_compatible_matches": [
                    {
                        "group": group.label,
                        "signs": show_signs(group.signs),
                        "new_assignments": printable_mapping(
                            {
                                sign: label
                                for sign, label in extended.items()
                                if sign not in mapping
                            }
                        ),
                    }
                    for group, extended in anchored
                ],
            }
        )
    return {
        "anchor_group": anchor.label,
        "anchor_signs": show_signs(anchor.signs),
        "crib": crib,
        "mapping": printable_mapping(mapping),
        "shape_compatible_groups": [group.label for group, _ in free],
        "shape_compatible_distinct_forms": len({group.signs for group, _ in free}),
        "same_form_elsewhere": [
            group.label
            for group in groups
            if group.label != anchor.label and group.signs == anchor.signs
        ],
        "assigned_sign_types": len(mapping),
        "covered_sign_occurrences": sum(
            sign in mapping for group in groups for sign in group.signs
        ),
        "probes_checked_independently": probe_results,
        "conditional_reading": {
            group.label: render_partial(group, mapping) for group in groups
        },
    }


def fit_joint_cribs(groups: list[Group], anchors: tuple[tuple[str, str], ...]) -> dict:
    by_label = {group.label: group for group in groups}
    mapping = {}
    fitted_forms = set()
    for label, crib in anchors:
        group = by_label[label]
        extended = extend_mapping(group.signs, tuple(crib.split("-")), mapping)
        if extended is None:
            raise ValueError(f"{crib} conflicts with the earlier assignments at {label}")
        mapping = extended
        fitted_forms.add(group.signs)
    return {
        "anchors": dict(anchors),
        "mapping": printable_mapping(mapping),
        "unfitted_fully_assigned_groups": {
            group.label: render_partial(group, mapping)
            for group in groups
            if group.signs not in fitted_forms and all(sign in mapping for sign in group.signs)
        },
        "conditional_reading": {
            group.label: render_partial(group, mapping) for group in groups
        },
    }


def analyze_cribs(groups: list[Group]) -> dict:
    return {
        "assumptions": [
            "One sign per syllabic label and an injective substitution.",
            "Group boundaries are preserved; the oblique stroke has no assigned sound.",
            "The damaged group is excluded from crib placement.",
            "The candidate strings are recalled examples, not a reference language corpus.",
        ],
        "linear_a": {
            "literal_sequence": list(LIBATION_FORMULA),
            "forward_contiguous_matches": match_formula(groups, LIBATION_FORMULA),
            "reverse_contiguous_matches": match_formula(groups, LIBATION_FORMULA, reverse=True),
            "anchor_experiment": evaluate_anchor(
                groups,
                "A14",
                LIBATION_FORMULA[0],
                LIBATION_FORMULA[1:] + ("a-sa-sa-ra-me",),
            ),
        },
        "linear_b": {
            "anchor_experiment": evaluate_anchor(groups, "A16", GREEK_TITLE, GREEK_PROBES),
            "joint_two_crib_fit": fit_joint_cribs(
                groups, (("A16", GREEK_TITLE), ("B28", "po-se-da-o-ne"))
            ),
        },
    }
