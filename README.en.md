# The Skipped Step · EP01

The brachistochrone problem — 500 s / 1920×1080

![Title](docs/stills-v2/final-01-title.jpg)

## Historical background

In June 1696, Johann Bernoulli published a public challenge in the *Acta Eruditorum*: find the curve of fastest descent for a body moving under gravity between two points. Galileo had held the answer to be a circular arc; Bernoulli had already obtained the cycloid and used it to challenge the European mathematical community.

On 29 January 1697, Newton solved the problem overnight after receiving the challenge and published anonymously in the *Philosophical Transactions*. The solution established the central method of eighteenth-century analytical mechanics: extremal problems need not depend on geometric intuition and can be derived from the variational conditions of a function.

The film narrates the proposal of the problem, the four independent solutions, and the formation of the calculus of variations.

## Structure

| Part | Content | Length |
|---|---|---|
| I | The 1696 challenge and the prevailing intuition | ~90 s |
| II | Fermat's principle and the optical analogy: Bernoulli's solution | ~110 s |
| III | Newton's anonymous solution and Bernoulli's response | ~90 s |
| IV | The Euler–Lagrange equation: from one problem to a general method | ~120 s |
| V | The geometry of the brachistochrone: the cycloid | ~90 s |

## Production

| Component | Notes |
|---|---|
| Lecture rendering | KaTeX typesetting driven by act-based scripts; see [lecture-engine](https://github.com/Shaun-wei-ly/lecture-engine) |
| Mathematical verification | `scripts/verify_math.py`, checked against the symbolic derivation |
| Score | Multi-track synthesis with loudness normalization and act envelopes |
| Film | 30 fps, 15,000 frames |

## Contents

| Directory | Content |
|---|---|
| `01-planning/` | Series proposal v1/v2, subtitle scripts (ZH/EN), experiment log, verification log, score design v3/v4 |
| `03-film/stills/` | Five key frames |
| `03-film/stills-v2/` | Ten act-level frames |
| `03-film/qc.json` | Film QC results |
| `04-research/` | Reference breakdown, measurement data, lecture-stage prototype |
| `scripts/` | Rendering and verification scripts |
| Releases | Film v2/v3/v4 and a slice |

## Known limitations

- Mathematical verification covers the main derivation; boundary cases are incomplete
- The score is a synthesized track; dynamics and mixing are not final
- Rendering depends on a local Chromium and ffmpeg

## License

MIT. Historical sources quoted in the film are public domain.
