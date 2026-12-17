# File map

| File or folder | Role |
|---|---|
| START_HERE.md | Installation, first checks, tested boundaries |
| README.md | Local research workflow, optional Codex wrapper, privacy and recovery |
| skills/sim-diff/SKILL.md | Complete standalone default skill |
| skills/sim-diff/references/configuration.md | Context, depth, scope, source, and output hinges |
| skills/sim-diff/references/theory.md | Structured two-axis/cone formalization and its limits |
| skills/sim-diff/references/evaluation.md | Paired experiments, holdouts, review, pruning |
| skills/sim-diff/assets/config.example.json | Editable live-workflow configuration template |
| skills/sim-diff/assets/profile.quantum-theory.json | Vocabulary and guard questions, not private facts |
| skills/sim-diff/agents/openai.yaml | Explicit-only Codex invocation metadata |
| variants/ | Three alternative standalone policies |
| scripts/simdiff_lab.py | Snapshot, prepare, run, validate, score, check commands |
| tests/test_lab.py | Deterministic tests, including local subprocess stubs |
| lab/cases/ | Eight synthetic development/regression cases and gold judgments |
| lab/review-template.json | Human/separately identified reviewer record |
| lab/pruning-log-template.json | One-change keep/revert decision record |
| examples/ | Hand-authored schema demo, not agent performance evidence |
| prompts/ | Local, chat, and experimental invocation prompts |
| PROVENANCE.md | What was recovered versus newly reconstructed |
| SOURCES.md | Verified external interface documentation |
| VALIDATION.md and validation/ | Actual validation record and logs |
| LICENSE and skill-folder LICENSE files | MIT for newly authored shareable kit |
| MANIFEST.sha256 | File integrity manifest for the distributed shareable tree |
| private-example/ (local handoff only) | Source-qualified known-pair reconstruction; not for public GitHub |

Generated runs are intentionally not shipped or tracked. Model logs can contain
private source text. Do not assume `.gitignore` protects a manually staged file.

## Visual communication additions (v0.4 visual pass)

| File | Role |
|---|---|
| `assets/visuals/sim-diff-vector-cone.svg` | Canonical GitHub README visual for anchor/cone/difference-vector intuition |
| `assets/visuals/sim-diff-vector-cone.png` | Raster fallback of the canonical visual |
| `assets/visuals/sim-diff-concept-board.png` | Optional broader concept-board rendering |
| `VISUAL_SPEC.md` | Visual semantics, edit constraints, and README embedding snippet |
| `AGENT_HANDOFF.md` | Step-by-step handoff for a local agent refining/integrating the visual |


---

📡 daily picks: [https://194-242-56-10.sslip.io/m/gh](https://194-242-56-10.sslip.io/m/gh)
