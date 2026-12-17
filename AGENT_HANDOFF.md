# Agent handoff — Sim-Diff README visual integration

## Mission

Integrate and refine the new **vector-cone visual language** for the public `sim-diff` skill repository without changing the scientific claims of the skill.

The user wants the README to communicate this picture immediately:

> The user's research is a central vector. Other research works are vectors around it. A similarity cone selects papers close enough in relevant structure. For a selected neighbor, a second vector running from the tip of the user's vector to the tip of the paper vector represents the **difference**. Similarity gets a paper into the neighborhood; the difference explains why it is not the same work.

## Read in this order

1. `README.md`
2. `assets/visuals/sim-diff-vector-cone.svg`
3. `VISUAL_SPEC.md`
4. `skills/sim-diff/SKILL.md`
5. `skills/sim-diff/references/theory.md`
6. `FILE_MAP.md`
7. `VALIDATION.md`

Do **not** begin by rewriting the skill. This task is primarily README communication and visual integration.

## Existing authoritative behavior to preserve

The skill compares research along independent dimensions, especially **objectives** and **techniques**, rather than collapsing them into a single unqualified similarity score. It then writes comparisons in the order:

`SIM -> DIFF -> TRANSFER`

The geometric picture is explanatory. It is not evidence that the implementation currently embeds papers into a learned vector space or computes literal cosine similarity.

## Files added by this visual pass

- `assets/visuals/sim-diff-vector-cone.svg` — canonical README diagram.
- `assets/visuals/sim-diff-vector-cone.png` — raster fallback.
- `assets/visuals/sim-diff-concept-board.png` — broader generated concept board; optional, not the canonical README asset.
- `VISUAL_SPEC.md` — semantic and visual constraints.
- `AGENT_HANDOFF.md` — this file.

## First actions

1. Open the SVG in a browser and at README scale.
2. Confirm that the **research arrow**, **similarity cone**, **paper vectors**, and **DIFF tip-to-tip vector** are legible without zooming.
3. Check `README.md` and ensure the SVG is shown immediately after the project title/pitch.
4. Compare visual wording with `SKILL.md` and `references/theory.md`; remove any visual claim stronger than the skill.
5. Run the existing package tests before and after any change.

## Permitted refinements

You may:

- adjust spacing, typography, line weights, labels, or responsive sizing;
- simplify labels if the diagram is crowded;
- improve dark/light GitHub compatibility;
- add a small second diagram illustrating objective-only vs technique-only neighbors;
- add accessible alt text;
- add README badges only if they correspond to real repository properties.

Do not:

- replace the cone with a single leaderboard score;
- claim a literal embedding backend exists;
- imply all papers inside the cone are equally useful;
- remove the explicit DIFF vector;
- silently change the admission rule in `SKILL.md`;
- turn ordinal similarity judgments into probabilities or percentages;
- add citations, benchmark numbers, or performance claims without evidence.

## Acceptance criteria

A successful pass satisfies all of the following:

- [ ] README opens with a polished visual at ordinary GitHub width.
- [ ] The user's research is one unmistakable straight anchor arrow.
- [ ] At least three other research vectors appear around it.
- [ ] A visible cone/wedge expresses the similarity neighborhood.
- [ ] One selected paper has a visible tip-to-tip DIFF vector from the anchor tip.
- [ ] SIM and DIFF are visually and conceptually distinct.
- [ ] The diagram says or strongly implies that the geometry is a metaphor for structured comparison, not a claimed embedding implementation.
- [ ] `SIM -> DIFF -> TRANSFER` remains the conceptual workflow.
- [ ] Existing tests still pass.
- [ ] Any changed/new assets are included in the package manifest.

## Suggested local checks

```bash
python3 -m unittest discover -s tests -v
python3 scripts/simdiff_lab.py check

# optional if installed
inkscape assets/visuals/sim-diff-vector-cone.svg \
  --export-type=png \
  --export-filename=/tmp/sim-diff-preview.png
```

Then inspect `/tmp/sim-diff-preview.png` or open the SVG in Firefox/Chromium.

## Deliverable back to the user

Return:

1. a screenshot or rendered preview;
2. the final `README.md` section;
3. any visual changes and why they were made;
4. tests actually run and their results;
5. a ZIP containing the complete repository-ready skill package.

Keep the response explicit about what was visually checked versus what was behaviorally tested.


---

[📡 free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
