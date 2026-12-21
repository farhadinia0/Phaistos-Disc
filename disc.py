"""Read the disc in conventional Evans sign numbers."""

import csv
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parent
Sign = int | None
Signs = tuple[Sign, ...]


@dataclass(frozen=True)
class Group:
    label: str
    signs: Signs
    stroke: bool
    turn_after: int | None = None

    @property
    def face(self) -> str:
        return self.label[0]

    @property
    def key(self) -> tuple[Signs, bool]:
        """A group identity including the incised stroke."""
        return self.signs, self.stroke

    @property
    def intact(self) -> bool:
        return None not in self.signs


def load_groups(path: Path = ROOT / "data" / "disc.tsv") -> list[Group]:
    groups = []
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames != ["group", "signs", "stroke", "turn_after"]:
            raise ValueError(f"{path}: unexpected columns")
        for line, row in enumerate(reader, 2):
            try:
                label = row["group"]
                if not re.fullmatch(r"[AB][1-9][0-9]*", label):
                    raise ValueError("invalid group label")
                signs = tuple(
                    None if token == "??" else int(token)
                    for token in row["signs"].split()
                )
                if not signs or any(
                    sign is not None and not 1 <= sign <= 45 for sign in signs
                ):
                    raise ValueError("sign numbers must be 01–45 or ??")
                if row["stroke"] not in ("0", "1"):
                    raise ValueError("stroke must be 0 or 1")
                turn_after = (
                    None if row["turn_after"] == "-" else int(row["turn_after"])
                )
                if turn_after is not None and not 0 <= turn_after <= len(signs):
                    raise ValueError("turn is outside the group")
                groups.append(Group(label, signs, row["stroke"] == "1", turn_after))
            except (TypeError, ValueError, AttributeError) as error:
                raise ValueError(f"{path}:{line}: {error}") from error

    labels = [group.label for group in groups]
    if not labels or len(set(labels)) != len(labels):
        raise ValueError("group labels must be present and unique")
    for face, face_groups in split_faces(groups).items():
        expected = [f"{face}{n}" for n in range(1, len(face_groups) + 1)]
        if [group.label for group in face_groups] != expected:
            raise ValueError(f"face {face} groups must be numbered consecutively")
    return groups


def split_faces(groups: Iterable[Group]) -> dict[str, list[Group]]:
    faces: dict[str, list[Group]] = {}
    for group in groups:
        faces.setdefault(group.face, []).append(group)
    return faces


def sign_text(sign: Sign) -> str:
    return "??" if sign is None else f"{sign:02d}"


def show_signs(signs: Signs) -> str:
    return " ".join(map(sign_text, signs))


def show_group(group: Group) -> str:
    return show_signs(group.signs) + ("/" if group.stroke else "")


def glyph(sign: Sign) -> str:
    return "⍰" if sign is None else chr(0x101CF + sign)


def sign_name(sign: int) -> str:
    return unicodedata.name(glyph(sign)).removeprefix("PHAISTOS DISC SIGN ")


def unique_sign_sequences(groups: Iterable[Group]) -> list[Signs]:
    """Keep one copy of each stamped form, leaving the damage marker in place."""
    return list(dict.fromkeys(group.signs for group in groups))
