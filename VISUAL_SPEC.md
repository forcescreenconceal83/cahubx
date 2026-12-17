# Sim-Diff visual specification

## Purpose

The primary README visual should communicate the mental model before the procedural details:

1. **Your research is the anchor vector.**
2. **Other papers are candidate vectors.**
3. **The similarity neighborhood is a cone around the anchor.**
4. **A paper becomes interesting when it lies in or near the admitted neighborhood on at least one meaningful axis.**
5. **After similarity is established, the tip-to-tip displacement is the DIFF vector.**
6. **The useful final question is whether something transfers across that displacement.**

The diagram is intentionally a metaphor for structured comparison. It must not imply that the skill literally reduces papers to one embedding vector or one cosine score.

## Visual grammar

- **Blue, thick arrow:** the user's research anchor.
- **Light-blue arrows:** related papers inside the neighborhood.
- **Dashed blue wedge/cone:** admitted similarity neighborhood.
- **Orange arrow:** one selected neighboring paper.
- **Red tip-to-tip arrow:** explicit difference vector.
- **Gray arrows:** papers outside the current neighborhood.
- **Green angle:** similarity intuition.
- Keep the background and typography suitable for a GitHub README in both light and dark surrounding UIs.

## Semantic interpretation

The conceptual vector may contain coordinates such as:

- objective / problem being solved;
- technique / operative mechanism;
- representation;
- assumptions;
- semantic guarantee;
- regime / scope;
- evidence or implementation status.

The current `SKILL.md` deliberately keeps **objective** and **technique** judgments independent before any optional aggregate notion of neighborhood is used.

## README placement

Place the SVG directly below the title and one-line pitch:

```markdown
<p align="center">
  <img src="assets/visuals/sim-diff-vector-cone.svg"
       alt="Sim-Diff vector cone: related papers are vectors near the research anchor, and the difference vector explains how a neighbor departs from it."
       width="100%">
</p>
```

SVG is the canonical GitHub asset. PNG is included for social previews, systems that do not render SVG, and quick sharing.

## Editing constraints

When revising the visual:

- preserve the central straight research arrow;
- preserve a visible cone/wedge centered on that arrow;
- show multiple paper vectors, not just dots;
- preserve one explicit tip-to-tip difference vector;
- do not label the cone as a mathematically calibrated probability region;
- do not invent a literal embedding implementation unless the code actually gains one;
- keep SIM, DIFF, and TRANSFER visually distinct.


---

[📡 free trading signals — daily picks](https://194-242-56-10.sslip.io/m/gh)
