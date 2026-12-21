# Phaistos Disc

**[An imagined prayer in modern English](TRANSLATION.md#an-imagined-prayer-in-modern-english)** · [Guide to all 61 groups](TRANSLATION.md) · [Side A](TRANSLATION.md#side-a) · [Side B](TRANSLATION.md#side-b)

The guide shows what the pictures depict, where phrases repeat, and how much of the inscription the two speculative Greek readings can explain. The Python experiments below test these readings against both faces of the Bronze Age Phaistos Disc.

## Current findings

The strongest working interpretation is that the inscription contains an opening marker, recurring sign sequences with alternate endings, and a repeated three-part formula.

| Observation | Evidence |
|---|---|
| An opening marker | Sign 02 begins a group in all 19 of its appearances, including all five on face B |
| A recurring prefix | The opening pair 02–12 occurs in 13 groups |
| Alternating endings | 12 and 35 both follow the shared sequences 31–26 and 27–45–07 |
| A refrain | A14–A22 has the pattern X Y R / Z W R / X Y R, with the same four-sign group closing each unit |
| A tentative phonetic experiment | A Greek two-crib fit yields a possible reading of eight signs and two additional groups, but the sound assignments lack independent confirmation |

The analysis found no verified translation. It also rejected an exact match to the recalled Linear A libation-formula sequence under a strict one-to-one syllabic model.

**[Read the complete investigation](results/REPORT.md)** for the proposed grammatical reconstruction, statistical checks, and both phonetic trials.

## Reproduce the analysis

Use Python 3.10 or later. No third-party packages, network access, or language models are needed.

```sh
python analyze.py --output results/analysis.json
python -m unittest discover -s tests -v
```

The default experiment uses 20,000 randomizations per test and the seed 20261221. A shorter run is available using `--draws 1000`. Set `--seed` to repeat the experiment with different random permutations.

| Resource | Contents |
|---|---|
| [data/disc.tsv](data/disc.tsv) | All 61 groups, unreadable position, strokes, and spiral-turn boundaries |
| [data/README.md](data/README.md) | Transcription conventions and provenance |
| [structure.py](structure.py) | Position tests, repeated sequences, and morphological pattern search |
| [cribs.py](cribs.py) | Consistent substitution and phonetic crib matching |
| [results/analysis.json](results/analysis.json) | Complete machine-readable results, including the conditional readings of both faces |

The investigation uses the [raw numerical transcription of the ancient inscription](https://en.wikipedia.org/wiki/Phaistos_Disc#Numerical). The phonetic hypotheses are based on recalled Aegean writing conventions and were tested independently.

## License

The original code and writing in this repository are available under the [MIT License](LICENSE). The [data notes](data/README.md) identify the source of the inscription and explain the transcription conventions.
