# Public release workflow

This repository is the independently maintained public distribution of Sim-Diff. Local experiments and private research remain outside this Git history.

## Promotion contract

1. Develop experiments, evaluation packets, and research-specific comparisons locally.
2. Select a candidate change deliberately; no automatic synchronization exists in either direction.
3. Review the candidate against the public boundary before copying it into this repository.
4. Run the deterministic checks and regenerate `MANIFEST.sha256` from this public tree.
5. Commit and review the public change here. Push only `main` to `pafloxy/sim-diff` after the local checks pass.

## Public boundary

Included material is limited to the reusable skills, variants, standard-library lab, synthetic fixtures, tests, documentation, canonical visuals, license, and validation evidence. Excluded material includes private research context, local experiment runs, secrets, caches, local agent/session records, and nested Git metadata.

## Verification

Run these commands from the repository root:

```bash
sha256sum -c MANIFEST.sha256
python3 -m unittest discover -s tests -v
python3 scripts/simdiff_lab.py check
```

The checks validate package structure and deterministic behavior. They do not establish scientific correctness, live retrieval performance, model quality, or complete isolation from a host environment.


---

📡 free trading signals — daily picks → [https://194-242-56-10.sslip.io/m/gh](https://194-242-56-10.sslip.io/m/gh)
