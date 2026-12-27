# Equilibria of planar Newtonian centers

[Note for review](proof.pdf) · [Source](proof.md) · [Minimum certificate checker](minima.py)

This is [Question 1 in Arustamyan, Cox, Lundberg, Perry and Rosen](https://arxiv.org/abs/2106.11416v1). For n distinct fixed positive masses, does the largest generic number of isolated equilibria in the plane under an inverse-distance potential plus a unit quadratic term equal 5n−5? The rotation center is fixed at zero; no central-configuration equations are imposed on the sources.

The note proposes a complex count with boundary corrections, a real upper bound of order n² 2ⁿ, a sharp n+3 count on a line through the origin and a method to verify counterexamples if found. It does not establish the proposed linear ceiling. The newer [finiteness theorem of Zhou](https://arxiv.org/abs/2611.33570v1) is not a sharp numerical upper bound.

### Minimum certificates

Use Python 3.10 or newer, from this folder. No external dependency is needed for these checks.

```
python3 -B minima.py example.json
python3 -B minima.py two-rings.json
python3 -B controls.py
```

Use a JSON object with exactly two lists. Every row is a triple of **strings** readable by Python's Fraction, for example "3/7", "0.024", "1e-10". The keys are:

- **sites**: x, y, positive mass. At least two, pairwise distinct positions.
- **balls**: x, y, positive radius. Closed balls must be pairwise disjoint and avoid all sites.

The checker uses a lower Hessian bound over each ball and a gradient bound at its center (§16). An accepted file with p balls proves at least p distinct nondegenerate minima. Under a small generic perturbation these persist, so the generic maximum is at least 2p+n−1. A file with p at least 2n−1 would refute the proposed bound. A failure to certify is inconclusive. This is a proposed sufficient test, not an official platform checker.

The [four-site](example.json) and [nine-site](two-rings.json) examples give 6 and 16 minima respectively, hence at least 15 and 40 equilibria in the generic optimization. These meet the target without exceeding it. The negative controls include a genuine saddle.

### Independent checks

```
python3 -B audit.py
python3 -B degrees.py
python3 -B probe.py
```

- The first uses python-flint 0.9.0 at 192 bits for a contraction check and an interval test of Hessian signature, including the saddle rejected by the minimum checker.
- The second uses SymPy 1.14.0 and exact distance elimination for the examples in §§13–14. Expected counts are 38, 20, 164 and 128 on the full finite complex cover. These include distance signs forbidden in the physical problem.
- The optional floating search used NumPy 2.5.5, 480 configurations and 280 starts per configuration. It can miss roots or count spurious ones. It suggested a double square; we rounded the masses and sites, refined candidate locations with mpmath, and certified the resulting rational example. Floating search results do not enter the proofs.

The upper bound needs expert review, in particular the local intersections over infinity, division by the cover degree, and the cost of the other sign choices.

### Provenance

[60 selected development events](development.jsonl) include [24 research checks](trace.jsonl), public progress notes, section drafts including an earlier §17 and technical tool calls. They are archival excerpts, not a complete transcript or code to execute. The latest section drafts reconstruct the Markdown manuscript. Use the final files above for reproduction.

Literature checks used the linked arXiv versions; the journal record of the source question was checked via Crossref. Citation searches included Semantic Scholar and OpenCitations; an OpenAlex citation-list request was rate limited. No exhaustive priority claim.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST): equal proposers, 50% each including supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted in literature research, mathematical derivation, software, verification and writing. Text and data CC BY 4.0, code Apache-2.0.
