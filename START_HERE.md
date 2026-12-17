# Start here — Sim-Diff local handoff

**Read in order:** this file → skills/sim-diff/SKILL.md → README.md.
For experiments, read skills/sim-diff/references/evaluation.md and PROVENANCE.md.
FILE_MAP.md explains all supporting files.

## What you have

A reconstructed v0.3 release of an objective/technique literature-comparison
workflow. The core skill is usable by itself. The optional Python lab snapshots
explicitly approved files, prepares frozen comparison packets, invokes an already
installed Codex client, validates structure, and computes narrow fixture metrics.
It is not a search engine, a background service, or a proof-verification system.

**Two distributions:** `sim-diff-local-handoff-v0.3.zip` additionally includes
`private-example/`, containing user-specific research context. Do not publish that
folder. `sim-diff-shareable-v0.3.zip` omits it and is the public-ready source tree.
The generic pack's MIT license does not relicense research papers or private text.

## First actions

From the extracted `sim-diff-repro-kit` directory:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/simdiff_lab.py check
```

No third-party Python packages or model credentials are required for those checks.
The code targets Python 3.8+; actual execution here used Python 3.13.5. Ubuntu
20.04/22.04 installations were not directly tested.

Install only the baseline initially:

```bash
DEST="$HOME/.agents/skills/sim-diff"
if [ -e "$DEST" ]; then
  printf 'Already exists; compare before replacing: %s\n' "$DEST"
else
  mkdir -p "$(dirname "$DEST")"
  cp -a skills/sim-diff "$DEST"
fi
```

Start a new Codex session, use `/skills` to check discovery, then explicitly invoke
`$sim-diff`. These host interfaces were checked against the official documentation
listed in SOURCES.md. Installation is not performed by this archive or this chat.

## A first comparison without live searching

```bash
python3 scripts/simdiff_lab.py prepare \
  --case lab/cases/D01.json --variant balanced --out runs/D01-balanced-01
```

This creates prompt.md, packet.json, result.schema.json, and input-manifest.json.
It does not call a model. Open prompt.md to inspect exactly what would be sent.
After reviewing it, run an authorized model using the README instructions.

For your own notes, use `prompts/LOCAL_FIRST_RUN.md`; for chat use
`prompts/CHAT_PROMPT.md`. Neither mode requires the other variants.

## What was actually tested

38 deterministic tests passed. The wrapper was exercised with a local fake Codex
process, not with a live model. The hand-authored demo is a format/arithmetic
fixture, not a model result. No controlled live search or comparative LLM trial
was run. No old V02 artifact or original trial log was recovered.

## Recovery

Each run directory is new and refuses overwrite. After a failed run, retain its
logs and prepare a new repetition. A changed frozen input is rejected. A failed
model call is not converted to a successful empty comparison. Review permissions
and local CLI compatibility; do not disable sandboxing to make a run pass.


---

📡 free trading signals — daily picks → [https://194-242-56-10.sslip.io/m/gh](https://194-242-56-10.sslip.io/m/gh)
