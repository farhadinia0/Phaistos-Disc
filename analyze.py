"""Reproduce the Phaistos Disc analysis using only the bundled data."""

import argparse
import hashlib
import json
from pathlib import Path

from cribs import analyze_cribs
from disc import ROOT, load_groups
from structure import analyze_structure


DEFAULT_DRAWS = 20_000
DEFAULT_SEED = 20261221


def analyze(draws: int = DEFAULT_DRAWS, seed: int = DEFAULT_SEED) -> dict:
    data = ROOT / "data" / "disc.tsv"
    groups = load_groups(data)
    digest = hashlib.sha256(data.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    return {
        "parameters": {
            "corpus": "data/disc.tsv",
            "corpus_sha256_normalized_newlines": digest,
            "random_seed": seed,
            "draws_per_test": draws,
        },
        "structure": analyze_structure(groups, draws, seed),
        "phonetic_experiments": analyze_cribs(groups),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draws", type=int, default=DEFAULT_DRAWS)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--output", type=Path, help="write JSON here instead of stdout")
    args = parser.parse_args()
    if args.draws < 1:
        parser.error("--draws must be at least one")

    report = json.dumps(analyze(args.draws, args.seed), indent=2) + "\n"
    if args.output is None:
        print(report, end="")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8", newline="\n")
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
