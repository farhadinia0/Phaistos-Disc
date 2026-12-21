# Independent decipherment attempt

**[Read the complete inscription with English notes and tentative readings](../TRANSLATION.md)**

The Phaistos Disc permits a partial reconstruction of its structure. Sign 02 behaves like an opening element, the pair 02–12 introduces several different sign sequences, and 12 and 35 occur in a shared ending position. Face A contains a passage built around a repeated closing group. These features give us a testable starting point for investigating the writing system.

A phonetic experiment with two Greek cribs produces a possible eight-sign mapping. An alternative test with a recalled Linear A formula fails to reproduce that formula. Neither experiment establishes the language or the meaning of the inscription.

## 1. The inscription

The working corpus uses the conventional Evans numbers for the 45 stamped signs. Each delimited group is traversed from the rim toward the centre of its face. A slash after a group denotes its incised oblique stroke.

| | Face A | Face B | Total |
|---|---:|---:|---:|
| Groups | 31 | 30 | 61 |
| Sign positions | 123 | 119 | 242 |
| Identified impressions | 122 | 119 | 241 |
| Distinct signs | 35 | 34 | 45 |
| Oblique strokes | 10 | 8 | 18 |

A8 contains the sole unreadable position in this transcription. Group lengths range from two to seven signs. The numerical source and conventions are documented in [the data notes](../data/README.md).

## 2. A possible opening marker

Sign 02 is the most conspicuous positional constraint in the corpus. It occurs 19 times, always as the first sign of its group.

| Pattern | Face A | Face B | Total |
|---|---:|---:|---:|
| 02 at the beginning | 14 | 5 | 19 |
| 02–12 at the beginning | 12 | 1 | 13 |
| 12 at the end | 3 | 1 | 4 |
| 12 in any other position | 0 | 0 | 0 |

Every occurrence of sign 12 is either immediately after an initial 02 or the final sign of a group. Unicode identifies 02 by its appearance as a plumed head and 12 as a shield. Their linguistic functions remain unknown.

**Working hypothesis.** Sign 02 could mark the start of a particular type of expression, such as a recurring grammatical prefix or a determinative. The pair 02–12 appears to be a longer opening element. Its frequency differs sharply between the two faces, which may reflect differences in their subject or structure.

This pattern survives collapsing exact copies of the same stamped group. There are 53 distinct group forms, including the damaged one. Fifteen contain an initial 02, and ten begin with 02–12. When the readable signs of each distinct group form are shuffled internally, neither observed count is reached in 20,000 trials. The permutation statistics use the largest count over all sign types and over all initial pairs.

A cross-face check selects 02 using A alone, then examines the five distinct forms containing it on B. All five have 02 in first position. Under uniform within-group ordering, their conditional probability of all doing so is 0.000625.

## 3. An alternating ending

Two different sign sequences share exactly the same contrast at their final edge.

| Shared sequence | Ending 12 | Ending 35 |
|---|---|---|
| 31–26 | A25 `31 26 12` | A9 `31 26 35` |
| 27–45–07 | A6 `27 45 07 12` | B2 `27 45 07 35` |

The simplest grammatical hypothesis is that 12 and 35 encode two different forms of a recurring ending. Here the left part stays identical while one terminal sign changes. Any phonetic proposal should account for both contrasts using the same two sign values.

Other possible families emerge from shared cores.

| Core | Related forms |
|---|---|
| 31–26 | `31 26 12` (A25), `31 26 35` (A9), `02 12 31 26/` (A16, A19, A22) |
| 13–01 | `13 01` (A30), `02 12 13 01` (A26), `02 12 13 01 18/` (A1), `13 01 39 33` (B7), `15 07 13 01 18` (B8) |
| 45–07 | `45 07/` (B30), `29 45 07/` (A3, B20), `07 45 07/` (B24), and the forms A6 and B2 above |
| 29–36–07–08 | `29 36 07 08/` (B18), `22 29 36 07 08/` (B21, B26) |
| 34–23–25 | `27 34 23 25` (B22), `29 34 23 25` (B29) |

These are candidate compositional units. The repeated sequences might represent stems and affixes, compounds, or another type of sign combination. Two examples of the same final alternation make this a concrete hypothesis, although the sample is too small to determine which grammatical categories are involved.

## 4. A possible refrain

The longest identical passage consists of three consecutive groups. It occurs at A14–A16 and A20–A22. The third group also occurs at A19, immediately after a different pair.

| Groups | First | Second | Closing group |
|---|---|---|---|
| A14–A16 | 02 27 25 10 23 18 | 28 01/ | 02 12 31 26/ |
| A17–A19 | 02 12 27 27 35 37 21 | 33 23 | 02 12 31 26/ |
| A20–A22 | 02 27 25 10 23 18 | 28 01/ | 02 12 31 26/ |

The passage has this structural reading.

```text
X   Y   R
Z   W   R
X   Y   R
```

`R` is the same closing formula in each unit. `X` and `Y` recur together on either side of the middle unit. The order and placement are compatible with a refrain, a repeated invocation, or a structured listing.

Randomly reordering whole groups within each face, preserving their frequency and stroke status, produced a duplicate three-group passage only 13 times in 20,000 trials. The estimated tail probability for an equally strong repeat is 0.000700.

The oblique stroke also travels consistently with exact repeated sign forms. All nine pairs of identical fully readable forms agree on whether a stroke is present. Randomly reassigning the strokes within each face yields a probability of 0.00890 for zero disagreements after the finite-simulation correction. The stroke may be part of a word's form or associated with how its repeated passage is used.

## 5. Attempting to recover the sounds

A useful test is to propose an actual string in a known Aegean syllabic notation and see whether the same assignments survive elsewhere. The following strings were recalled from general knowledge of Linear A and Linear B. The experiments assume one group per word, one sign per syllabic label, and one-to-one substitution. They leave the damaged group out of matching and treat the oblique stroke separately.

### Linear A ritual formula

A recalled conventional transliteration of a Linear A libation formula begins with `a-ta-i-*301-wa-ja`. The designation `*301` refers to a sign of uncertain value. The only two six-sign groups on the disc are A14 and A20, and they are identical. Assigning the recalled opening to A14 gives this provisional substitution.

| Disc sign | 02 | 27 | 25 | 10 | 23 | 18 |
|---|---|---|---|---|---|---|
| Proposed label | a | ta | i | *301 | wa | ja |

The candidate was then checked against the other recalled components.

| Crib | Shape-compatible groups | Groups compatible with the same map |
|---|---:|---:|
| ja-sa-sa-ra-me | 1 | 0 |
| u-na-ka-na-si | 0 | 0 |
| i-pi-na-ma | 21 | 0 |
| si-ru-te | 14 | 7 |
| a-sa-sa-ra-me | 1 | 0 |

For example, B13 has the right repeated-sign pattern for `ja-sa-sa-ra-me`, but would require 29 to represent `ja`, already assigned to 18. The internal repetition required by `u-na-ka-na-si` occurs in no fully readable group of the appropriate length. The literal five-group formula therefore has zero consistent consecutive matches in either traversal direction.

The six assignments fit the chosen opening by construction. The remainder of the formula gives no independent phonetic confirmation. This rejects the specific literal match under the model assumptions. The possibility of a different text in the same language remains open.

### Mycenaean Greek religious title

The repeated closing group at A16, A19 and A22 invites a different experiment. Suppose `02 12 31 26` represents the Linear B spelling `po-ti-ni-ja`, conventionally interpreted as a title meaning “Mistress”.

This assigns 02 to `po`, 12 to `ti`, 31 to `ni`, and 26 to `ja`. Twenty-one groups, representing nineteen distinct forms, have the appropriate four-distinct-sign shape. The repetition of the closing group motivated the choice of placement.

A second recalled name, `po-se-da-o-ne` (to Poseidon in conventional Mycenaean Greek notation), has eleven shape-compatible placements without the first anchor. With the four values fixed, exactly one candidate remains, B28. Any proposed five-syllable word beginning with `po` and continuing with four distinct, previously unused syllables would select that same group.

| Group | Signs | Hypothesized reading |
|---|---|---|
| A16, A19, A22 | 02 12 31 26/ | po-ti-ni-ja/ |
| B28 | 02 06 35 23 07 | po-se-da-o-ne |

Combining these two cribs assigns eight distinct sign values. Two groups outside the fitted forms can now be rendered in their entirety.

| Group | Predicted by the eight assignments |
|---|---|
| A9 | ni-ja-da |
| A25 | ni-ja-ti |

These readings have no independently identified lexical meaning in this experiment. The additional probes `a-ta-na-po-ti-ni-ja` and `e-re-u-ti-ja` have no compatible placements under the four-sign anchor. The B28 placement introduces four new assignments and therefore supplies little independent phonetic information. The provisional Greek reading is a concrete trial that remains unsubstantiated.

The two experiments assign different sounds to sign 02 and can each be extended consistently on the groups used to construct them. Internal repetition alone cannot choose between these assignments.

## 6. Assessment

The strongest partial reconstruction is a recurring opening element, a possible morphological ending contrast, and a repeated closing formula on face A. A ritual or formulaic use is plausible from the three-part passage. The exact meaning of any group, the language, and the sounds represented by the signs remain unresolved.

The most useful evidence for a further decipherment would be an independently attested reading that explains each occurrence of 02 and 12, predicts the 12/35 alternation on both shared sequences, and supplies interpretable readings for groups that were not used to fit its sign values.

## Reproduction and uncertainty

The tests use 20,000 seeded random permutations each. For an observed statistic with `b` equally or more extreme simulated values out of `N` draws, the reported Monte Carlo probability is `(b + 1) / (N + 1)`.

| Diagnostic | Null distribution | Extreme draws | Estimated tail probability |
|---|---|---:|---:|
| Highest frequency of a sign confined to first position | Shuffle within distinct group forms | 0 / 20,000 | 0.000050 |
| Largest initial-bigram count | Shuffle within distinct group forms | 0 / 20,000 | 0.000050 |
| Identical runs of three groups | Shuffle groups within each face | 13 / 20,000 | 0.000700 |
| Stroke disagreements for identical sign forms | Shuffle strokes within each face | 177 / 20,000 | 0.008900 |

The first two estimates are at the finite simulation's resolution. All tests are exploratory, including the cross-face diagnostic, because the corpus was inspected before the hypotheses were set. Shuffling describes narrow null models for ordering and placement. Both faces come from one artifact and may share a production process. The probabilities measure the observed degree of organization under those models and cannot establish a phonetic system or particular language.

The complete outputs, including every compatible crib placement, are preserved in [analysis.json](analysis.json). The committed run was produced with Python 3.12 and seed 20261221.
