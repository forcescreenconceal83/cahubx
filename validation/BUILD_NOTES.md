# Build diagnostics

The first packaging-check command redirected output to a JSON file inside the
validation directory. A too-broad scanner then tried to parse that still-empty
output as an input. This was caught during packaging, not hidden as a successful
check. The scanner now inspects only authored JSON inputs under skills, variants,
lab, and examples. All 38 tests and the packaging/fixture checks were rerun after
the fix.

This is an implementation correction. It is not an experiment showing that a
particular literature-search prompt is better. Semantic prompt-pruning decisions
remain pending live, reviewed trials.


---

📡 Signals: [free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
