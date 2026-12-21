# Inscription data

`disc.tsv` records the numerical transcription of the ancient disc from the outer rim toward the centre of each face. Face A has 31 delimited groups and face B has 30.

The source for the raw sign sequences, oblique strokes, and spiral-turn locations is the [numerical transcription of the Phaistos Disc](https://en.wikipedia.org/wiki/Phaistos_Disc#Numerical), which uses the conventional Evans sign numbers. The data are the ancient inscription expressed as numbers. The reading experiments in this repository were developed independently of published decipherment proposals.

| Column | Meaning |
|---|---|
| `group` | Conventional face and group identifier, in rim-to-centre order |
| `signs` | Evans sign numbers 01–45, with `??` for the illegible position at the end of A8 |
| `stroke` | 1 if an incised oblique stroke follows the final sign, 0 otherwise |
| `turn_after` | Number of signs in this group before entering the next spiral turn. `-` if there is no transition recorded |

There are 242 sign positions, including one unreadable position, and 241 identified impressions. The signs in A8 are left as transcribed without a restoration. The 18 oblique strokes are encoded separately from the 45 stamped sign types. Radial separators are represented by group boundaries.

The start-of-text markers imply rim-to-centre traversal on each face. The relative order of the two faces and the linguistic status of the delimited groups are uncertain. The analysis treats the faces separately when testing adjacency.

This corpus records the standard sign identities. Sign rotations, erased marks, and possible restampings would require a separate palaeographic edition.

For computing glyphs from the numeric IDs, sign `n` has Unicode code point `U+101CF + n`. The oblique stroke is U+101FD.
