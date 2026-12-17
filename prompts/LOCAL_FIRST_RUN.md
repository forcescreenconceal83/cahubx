# First local run

Paste this inside a dedicated run workspace after making an approved source
snapshot and editing config.json. These are agent prompts, not shell commands.

## Phase 1 — anchor only

```text
$sim-diff
Mode: anchor.
Read config.json and only the files in its approved allowlist.
Use the quantum-theory profile as vocabulary and guard questions, not as facts
about my current research.

Reconstruct the precise objectives, semantic guarantee, representations,
techniques, assumptions, current proof status, and open questions.
Cite exact source file/section/line locations; identify missing sources and conflicts.
Keep independent research questions separate.
Write results/anchor.md and stop before external searching.
Do not modify original inputs or inspect unrelated notes.
```

## Phase 2 — discovery after anchor review

```text
$sim-diff
Mode: discover.
Use the approved results/anchor.md and config.json. Freeze this anchor revision.
Search objective and technique neighborhoods separately; include structural
bridges only with a concrete correspondence. Public quantum-theory vocabulary
may be used in queries; do not send unpublished source passages or private paths.

Inspect the method/proof passages needed to establish technique matches.
Retain technique-only neighbors even when their application differs.
Write SIM, then DIFF, then TRANSFER for each selected work.
Separate already-known papers from new-to-me papers.
Write the report, comparison records, query log, source register, and run manifest
under results/. Include evidence gaps, actual tool use, and unavailable telemetry.
Do not call a bounded search a novelty proof or an exhaustive review.
```


---

[📡 free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
