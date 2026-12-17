# Two neighborhoods, then a meaningful delta

This is a proposed operationalization of the user's vector/cone picture, not a
claim of a learned scientific geometry.

Represent an anchor or paper by a structured record:

$$
R = (O,T,A,G,E),
$$

where O is the desired objective, T the technique, A the assumptions and regime,
G the precise semantic guarantee, and E the evidence pointers. G and A qualify
comparisons on both main axes; they are not silently folded into a similarity
percentage. A paper may have multiple objectives or techniques.

With independently judged scores, use:

$$
N(a) = \{p:s_O(a,p)\geq \tau_O\}\cup\{p:s_T(a,p)\geq \tau_T\}.
$$

The exploratory bridge set is separate and requires a named correspondence and a
falsifiable transfer question. Unknown scores do not satisfy a numerical
threshold; they enter an unresolved queue, not a negative-evidence bin.

If an embedding implementation is added, the cones live in **separate feature
spaces** and their inverse images select papers. Angles are meaningful only after
specifying encoders, normalization, similarity calibration, and missing-data
handling. The present implementation uses ordinal human/agent judgments and
requires no embeddings. It does not compute a geometric cone or cosine distance.

Difference is a structured relation, for example:

$$
\Delta(a,p)=\big(\Delta O,\Delta T,\Delta A,\Delta G\big).
$$

Examples are a change from state equivalence to restricted-measurement
statistics; a different promise on inputs; or a shared elimination mechanism
applied to different optimization objectives. It is not meaningful to subtract
arbitrary prose vectors and call that a scientific explanation.

Similarity and transfer are different questions. A shared method can fail to
transfer because its assumptions are violated. A modest analogy can still suggest
a decisive experiment. Likewise, new to the reader is not new to the literature.

The current defaults are hypotheses to test. No theorem asserts that this
retrieval policy maximizes relevance or that its ordinal thresholds are calibrated.
