> 🚀 **free trading signals — daily picks** — [start here](https://194-242-56-10.sslip.io/m/gh)

# Sim-Diff: objective and technique neighborhoods

**Find the common structure. Explain the difference. Test the transfer.**

A standalone, domain-agnostic Agent Skill with a quantum-theory profile and an optional standard-library experimental lab. Version 0.3.0-reconstructed.

<p align="center">
  <img src="assets/visuals/sim-diff-vector-cone.svg" alt="Sim-Diff vector cone: related papers are vectors near the research anchor, and the difference vector explains how a neighbor departs from it." width="100%">
</p>

### Mental model

Think of your current research question as an **anchor vector**. Nearby papers form a cone of sufficiently similar work: some may match the objective, some the operative technique, and some both. Once a paper enters that neighborhood, Sim-Diff asks a second question: **what is the displacement from your work to theirs?** That tip-to-tip displacement is the `DIFF` vector: the assumptions, representation, mechanism, scope, guarantee, or other structure that makes the neighboring work genuinely different. The geometry is a reasoning metaphor; it does not mean the current skill uses one learned embedding or a literal cosine threshold.

## Architecture

```text
Approved notes / explicit question
             |
             v
       #BuildAnchor --> @frozen-anchor
                            |
              +-------------+-------------+
              v             v             v
       #ObjectiveSearch #TechniqueSearch #BridgeSearch
              |             |             |
              +-------------+-------------+
                            v
                 #InspectPrimaryEvidence
                            |
                    @two-axis-judgments
                            v
                    #SIM --> #DIFF --> #TRANSFER
                            |
                     @report + @receipts
                            v
                   #ReviewAndPrune
```

This is an explanatory map, not a claim that a deterministic semantic-search implementation exists. The agent performs literature reasoning and any available retrieval; the Python helper checks boundaries and artifacts.

## 1. Requirements and installation

For the standalone skill, you need an agent/chat client that can read Markdown. To discover new papers, you need an authorized browsing/search capability. For deterministic checks, you need Python 3.8+ and the standard library. For the optional model wrapper, you need an installed and authenticated `codex` executable. No embedding API, vector database, scheduler, or literature plugin is required.

The current documented Codex discovery locations include `.agents/skills` in the project and `$HOME/.agents/skills` for personal use. Copy the entire baseline folder, not only its references. Use `/skills` or `$sim-diff`; restart if it is not discovered. See SOURCES.md for the official references and verification date. The supplied metadata disables implicit invocation, so experiments are deliberate. A direct folder works for local authoring; this is not a signed marketplace plugin.

The variants are standalone directories:

| CLI selector | Folder | Intended tradeoff |
|---|---|---|
| balanced | skills/sim-diff | Independent axes, adaptive evidence depth |
| lite | variants/sim-diff-lite | Lower search/reading budget; not weaker fidelity |
| geometry | variants/sim-diff-geometry | More explicit structural feature mapping |
| evidence | variants/sim-diff-evidence | Two-sided evidence ledger before comparison |
All preserve the same core boundaries. Lite has a smaller work budget, not a
claim of a shorter instruction file or measured token saving. Install one variant
at a time initially; the lab can load any variant directly from this source tree.

## 2. Deterministic smoke test

```bash
python3 -m unittest discover -s tests -v
python3 scripts/simdiff_lab.py check
python3 scripts/simdiff_lab.py validate \
  --packet examples/demo-packet.json \
  --result examples/handwritten-demo-result.json
python3 scripts/simdiff_lab.py score \
  --packet examples/demo-packet.json \
  --result examples/handwritten-demo-result.json \
  --case lab/cases/D01.json
```

The last command checks metric arithmetic against a **hand-authored synthetic
answer**. Its perfect scores are not evidence of model quality.

## 3. One real model comparison

Choose an exact model identifier available in your local client. No model name,
subscription entitlement, price, or provider fallback is assumed.

```bash
python3 scripts/simdiff_lab.py prepare \
  --case lab/cases/D01.json --variant balanced --out runs/D01-balanced-01

# Review runs/D01-balanced-01/prompt.md before authorizing remote inference.
read -r -p 'Exact authorized model ID: ' MODEL
python3 scripts/simdiff_lab.py run \
  --workdir runs/D01-balanced-01 --model "$MODEL" --effort high --timeout 600

python3 scripts/simdiff_lab.py score \
  --packet runs/D01-balanced-01/packet.json \
  --result runs/D01-balanced-01/result.json --case lab/cases/D01.json
```

The wrapper invokes `codex exec` with a read-only shell sandbox, builtin web search
disabled, a fresh ephemeral session, JSONL events, and a final JSON output file.
`--skip-git-repo-check` is used only because these newly generated comparison
capsules are not Git repositories. It does not disable the sandbox.
The client writes the final result; the model is not asked to mutate input files.
Exact command, version, process result, elapsed time, reported usage, diagnostics,
and frozen-input hashes are recorded. An exit code of zero means process success;
it still does not certify scientific correctness.

**Isolation warning:** a read-only sandbox limits writes, not necessarily all
reads. A prompt saying “use only this packet” does not hide sibling files, user
skills, hooks, or configured MCP tools. The wrapper does not silently rewrite
personal Codex configuration. For rigorous blinded evaluation, run in a reviewed
isolated environment with only the prepared capsule exposed and without gold
files or unrelated memory/tools. In ordinary local use, review the inherited
configuration and treat this as a small workflow pilot, not a leakage-proof study.
Local execution may use remote inference. Never publish prompts/logs containing
private notes, credentials, or provider session identifiers without review.

The real client was not available in the build environment. CLI/API drift is a
local integration dependency; inspect `codex --help` and `codex exec --help`.

## 4. Run on your own research

Use one relevant source subset; do not start by giving the agent all your files.
The helper supports explicit `.md`, `.tex`, `.txt`, `.bib`, `.json`, and `.pdf`
files. It copies bytes only; it does not parse PDFs, execute TeX, or follow wikilinks.

```bash
# Replace these two values with your actual locations.
VAULT="$HOME/path/to/research-vault"
RUN="$HOME/sim-diff-runs/research-01"

python3 scripts/simdiff_lab.py snapshot \
  --root "$VAULT" \
  --include 'project-summary.md' \
  --include 'paper/current-section.tex' \
  --out "$RUN/inputs"

cp skills/sim-diff/assets/config.example.json "$RUN/config.json"
```

Edit config.json: set the actual anchor question, allowed files relative to RUN,
profile, date window, budget, known papers, and `output_dir` to `results`.
Set `anchor.files` and `context.allowlist` to the actual `inputs/...` paths.
Do not leave placeholder strings in place.

Launch an interactive session **in the run directory**, not at the vault root:

```bash
cd "$RUN"
git init -q
codex --search --sandbox workspace-write --ask-for-approval on-request
```

First use the anchor-only prompt in prompts/LOCAL_FIRST_RUN.md. Review it; then
request discovery. The workspace-write mode is for this dedicated output/capsule
workspace, not permission to modify your canonical manuscript. Do not expand
permissions if source access or networking fails; resolve the intended scope.
Live query/fetch logs and evidence versions need to be written by the agent. The
fixed-corpus wrapper does not implement live retrieval or enforce soft search
budgets. Source confidentiality and provider policies remain your responsibility.

For a fixed-corpus experiment with your real work, create a case JSON following
lab/cases/D01.json, replacing synthetic source text with approved excerpts and
explicit source identifiers. Keep gold labels outside the model packet. Add
page/section/original-file metadata in your local evidence ledger. Source packet
line numbers identify the frozen text; they are not PDF page numbers.

## 5. Compare and prune variants

Prepare separate run directories for balanced and one variant. Use the same
case/model/effort. Repeat with fresh directories, alternate order, record actual
usage, and review using lab/review-template.json. Do not copy a favored model's
answer into another run's prompt. Use prompts/ABLATION.md and the evaluation
reference for staged comparison, then an unseen project holdout.

`score` emits only narrow selection metrics. It does not judge whether citations
entail claims. A passing validator does not make a paper's objective equivalent
to yours. That part still needs competent reading.

## 6. Chat use

Supply SKILL.md as instructions plus your chosen research anchor and available
sources. The main file is self-contained. Add configuration or the domain profile
when useful; the Python lab is unnecessary. No chat is assumed able to see a
local vault merely because Codex can. See prompts/CHAT_PROMPT.md.

## 7. Reproducibility and sharing

The same bytes, source passages, configuration, and workflow can be replayed.
Live search results and stochastic model outputs are not guaranteed identical.
Pin source versions and retain their hashes; record actual model versions when
exposed, leaving unresolved aliases explicit. No monetary costs are inferred.

Use the shareable archive for GitHub. Review all files before committing; the
private supplement and generated runs are deliberately excluded/ignored. Do not
upload unpublished PDFs or third-party full texts under this pack's MIT license.
See PROVENANCE.md, VALIDATION.md, and validation/ for exact tested boundaries.


---

**📡 free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
