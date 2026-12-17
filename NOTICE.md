# Source acknowledgements

The statement and definitions at the start of [Erdos117Exact.lean](Erdos117Exact.lean) are adapted from [Erdős Problem 117 in Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/8e40629163e99a3f23f0a840aa5d5b9ba4351752/FormalConjectures/ErdosProblems/117.lean).

Copyright 2026 The Formal Conjectures Authors. The upstream material is licensed under the [Apache License, Version 2.0](LICENSES/Apache-2.0.txt). The source retains its original notice. This version adapts the imports, supplies proofs and adds the sharp numerical statement and the proof following the paper.

The numerical result and its proof follow Theorem 1.1 of [*Abelian covers and the index of the centre in a group*](https://arxiv.org/abs/2611.15068) (arXiv:2611.15068). The [proof guide](docs/proof.md#section-index) maps the sections of the paper to Lean declarations.

Lake fetches the following projects at the revisions recorded in the [manifest](lake-manifest.json).

- [Mathlib](https://github.com/leanprover-community/mathlib4/tree/074063781836922cb02701cd12943c9f51731afa) supplies the mathematical library.
- [TauCeti](https://github.com/TauCetiProject/TauCeti/tree/1f9b4414105d86e487a4ac4c3d3397076a44d0d2) supplies definitions used by the classification.
- [CFSG](https://github.com/AxiomMath/CFSG/tree/965a0775e82217494217503621b843e1b0e1e337) supplies the formal classification of finite simple groups.

Each dependency retains its own license.
