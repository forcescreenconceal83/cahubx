# Configuration contract

Configuration is agent input, not an installed service. The skill does not watch a
vault or run a daily job simply because this file exists. Load config.example.json
explicitly; replace the question and allowlist. These keys are instructions for
the agent. The lab CLI does **not** implement arbitrary live-search configuration.

| Hinge | Values / decision |
|---|---|
| Anchor | Explicit question/file; inferred from approved notes; reviewed capsule |
| Scope | Exact file allowlist; separately approved linked notes; no automatic whole-vault scan |
| Domain | Generic core; optional ontology and guard vocabulary |
| Objective granularity | Broad outcome plus exact semantic guarantee |
| Technique granularity | Tool family plus actual influence/transformation mechanism |
| Discovery | Objective / technique / structural bridge queries; do not replace OR by AND |
| Date | All-time foundations or a specified new-paper window; log version dates |
| Evidence budget | Triage / balanced / focused proof or algorithm reading |
| Known literature | Keep as calibration baselines; label already known |
| Output | Top neighbors, detailed cards, or machine-readable comparison records |
| Automation | Manual agent invocation; optional CLI wrapper for fixed-corpus tests |
| Privacy | Approved public query terms; authorized provider; read-only canonical sources |

A request can choose a smaller output without weakening evidence standards.
Technique-first display can coexist with independent objective retrieval. Set
search priorities, not an early combined relevance score.

If there is a research-memory dispatcher, it constructs the capsule and chooses
the provider. This skill consumes the capsule; it does not bypass the dispatcher.
Standalone use needs no dispatcher implementation. Enforced filesystem isolation
requires a separately configured environment; the Python snapshot helper merely
copies explicitly listed regular files and rejects symlinks/path escapes.

No author-machine paths, proprietary embedding service, API key, Zotero plugin,
or database are required. Existing literature tools can be adapters, but their
presence must be checked rather than assumed.


---

[📡 free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
