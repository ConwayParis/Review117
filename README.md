# Erdős Problem 117 in Lean 4

**The exact abelian covering profile**

[Proof guide](docs/proof.md) · [Independent statement](review/Target117.lean) · [Verification instructions](review/README.md) · [Verification record](docs/verification.md)

Erdős Problem 117 asks how many abelian subgroups suffice to cover a group if every set of $n+1$ distinct elements contains a commuting pair. Write $h(n)$ for the **least** number that works for every such group, finite or infinite.

Theorem 1.1 of [*Abelian covers and the index of the centre in a group*](https://arxiv.org/abs/2611.15068) gives the following values.

| Largest allowed size of a pairwise noncommuting set | Exact value of $h(n)$ |
| --- | --- |
| $n=1,2$ | $1$ |
| $3\le n\le 6$ | $n$ |
| $n=7,8$ | $10$ |
| $n\ge 9$ | $1+2^{\lfloor(n-1)/2\rfloor}$ |

One example explains both exceptional values at 7 and 8. A group constructed from a four-dimensional symplectic space over $\mathbf F_3$ has no eight pairwise noncommuting elements, yet every abelian cover needs at least ten subgroups.

This formalization addresses the numerical profile. The relation to the central index and the classification of the common extremizers are separate conclusions of the paper.

## Verification status

**A complete Lean 4.35.0 build of this edition is pending.** A previous build of the original source checked all four ranges separately with the formal classification of finite simple groups. A second run tested the argument in the last part of the file with a classification parameter. The final declaration supplies the classification theorem in the source.

The [historical reports](docs/verification.md) record runs on earlier versions of the source. They use the current names of 31 renamed declarations. The statement, proof steps and line numbers are unchanged.

## Check the statement

Start with the [first 21 lines of Target117.lean](review/Target117.lean#L1-L21). This file imports only Mathlib. It states the problem using sets of exactly $n+1$ elements, the equation $xy=yx$ and the least universal covering bound. [Audit117.lean](review/Audit117.lean) requires the project theorem to imply that statement without any classification premise and checks its transitive axioms.

The [final declaration](Erdos117Exact.lean#L36150-L36156) in the namespace `Erdos117` is

```lean
theorem erdos_117.variants.profile_numeric_article (n : ℕ) (hn : 1 ≤ n) :
    erdos117H n = if n ≤ 2 then 1 else if n ≤ 6 then n else if n ≤ 8 then 10
      else 1 + 2^((n-1)/2) :=
  article_table_of_simple_117 simple_classification_44_117 n hn
```

The [proof guide](docs/proof.md#section-index) follows the paper through 24 sections and subsections. The single Lean file orders results by dependency. Comments about open steps in the earlier development refer to the proof at that point.

## Build and verify

Install [Lean via elan](https://lean-lang.org/install/), Git and Python 3.9 or later. Extract this archive and run the following commands from the folder containing `README.md`. The first command checks integrity offline. The second starts the full Lean build.

```sh
python3 scripts/verify.py --source-only
python3 scripts/verify.py
```

The full command checks the pinned inputs, builds the proof, checks the 962 axiom reports and 48 proof dependencies, then checks the newly built module against the independent statement. Look for `verified.txt` in the run directory printed by the script.

The first build can take many hours and substantial disk space. The reference job used precompiled CFSG modules. Keep `.lake` for subsequent runs. In VS Code, open the project folder, install the [Lean 4 extension](https://marketplace.visualstudio.com/items?itemName=leanprover.lean4) and use **⇧⌘B** on macOS or **Ctrl+Shift+B** on Linux and Windows. Let the first dependency installation finish before opening the large source file.

See [source acknowledgements](NOTICE.md) for the original problem statement and dependencies.
