# Validation boundary

Build environment: Python 3.13.5, Linux. Date: 2026-09-18.

## Executed

- 38 deterministic unittest cases passed; raw output is in validation/.
- Four standalone skill frontmatters and eight synthetic fixture records checked.
- Schema/range/two-sided-reference validation of the hand-authored example.
- Arithmetic on that example's known fixture labels.
- Snapshot tests for source preservation, path traversal, symlinks, size caps,
  and overwrite refusal; input-hash mutation detection.
- Subprocess-wrapper success and failure paths using a fake local executable.
  The stub's token numbers are test data, not measured model use.

The checks validate this implementation and selected structural invariants.
They do not validate the meaning of a citation or the scientific analysis.

## Not executed

- Live Codex execution, authentication, or skill discovery on the user's machine.
- Real-model comparison across variants or actual token/cost measurements.
- Live-retrieval benchmark, independent expert evaluation, or prompt pruning on
  unseen research projects.
- Ubuntu 20.04/22.04 or Python 3.8 runtime tests (3.8 grammar is checked separately).
- Reproduction of any earlier claimed V0/V02 run.
- Security-isolation audit. Prompt allowlists and read-only mode are not a
  complete barrier to all reads or inherited external tools.

No variant has earned an empirical superiority claim. Balanced is the default
because it preserves the requested structure without the additional variant
steps, not because a benchmark crowned it.
