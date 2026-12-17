# Experimental protocol

## Separate what is measured

1. Anchor extraction: use a fixed, permissioned source snapshot and an expert
   source-backed anchor. Score mistaken goals, missing mechanisms, lost qualifiers,
   conflated projects, and treating conjectures as established results.
2. Fixed-corpus comparison: give every variant the same anchor and source texts.
   This tests comparison, abstention, and output discipline, **not discovery**.
3. Live retrieval: use the same reviewed anchor, providers, initial seeds, date
   window, and work limits. Record actual queries and fetched versions. Measure
   overlap with a separately assembled, adjudicated candidate pool; do not claim
   recall against all existing papers.

## Paired trial

Use baseline sim-diff plus one variant. Fix model and reasoning effort; run fresh
sessions, alternate order, and start with at least three repetitions per case as a
pilot, not as a power calculation. Request actual usage telemetry. Missing token
or provider-cost data remain null. Token cost is not instruction word count.

The supplied synthetic packets contain invented research scenarios, not real
publications. Development cases are D01-D04; H01-H04 are provisional regression
holdouts. The author has seen all eight, so these are **not** independent evidence
of generalization. For real pruning, reserve unseen user-selected anchors or
papers and keep adjudication files outside the model's readable environment.

## Human review

Blind the reviewer to variant identity where practical. Grade each report on
0-2 for meaningful SIM, consequential DIFF, assumption-aware TRANSFER, and
source-to-claim fidelity. Record reviewer identity and explanations. Human
judgments and model self-reviews are different provenance classes.

Log false matches, missed technique-only neighbors, missed objective-only
neighbors, correct abstention, fabricated references, unsupported source-absence
claims, and scope violations. Keep these separate instead of hiding them inside a
single quality score. A valid JSON file is not a valid scientific comparison.

## Pruning rule

Freeze a proposed change before evaluating it. Change one component at a time:
anchor detail, query split, evidence escalation, SIM-before-DIFF ordering, or
output verbosity. An AND-gate or weighted-average ablation can be a negative
control; it is not a recommended skill variant.

Keep a change only when its reviewed tradeoff is acceptable on paired development
runs and survives a frozen holdout. Investigate any increase in fabricated claims
or loss of mechanism-only neighbors. Prefer the simpler variant when evidence
shows comparable quality within a **predeclared user tolerance**. No default
numerical tolerance is claimed optimal. Keep/revert decisions require observed
results, not a count of keywords in the prompt.

The CLI's `score` reports selection precision and recall **within the supplied
labeled packet**, plus objective-only/technique-only retention and expected
disposition agreement. It does not grade entailment, theorem correctness,
scientific novelty, or transfer usefulness; the human rubric does that.


---

📡 Signals: [free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
