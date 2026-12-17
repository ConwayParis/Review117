# Independent check of the numerical theorem

[Overview](../README.md) · [Reader’s statement](Target117.lean) · [Proof application](Audit117.lean) · [Verification record](../docs/verification.md)

The two Lean files in this directory separate the mathematical statement a reader can inspect from the proof supplied by the project. The check covers the numerical part of [Theorem 1.1](https://arxiv.org/abs/2611.15068).

## 1. Check the statement before the proof

Read [lines 1–21](Target117.lean#L1-L21) first. The only import is Mathlib. The statement quantifies over all groups with underlying type in `Type`, with no finiteness assumption.

- `value` gives the four numerical cases.
- `cover G m` requires at most $m$ abelian subgroups whose union is $G$.
- `bounds n` requires that bound for **every** group in which each set of exactly $n+1$ elements contains two distinct elements satisfying $xy=yx$.
- `Claim` requires `IsLeast (bounds n) (value n)` for each positive $n$. This asserts both that the bound works and that no smaller universal bound works.

The [rest of the file](Target117.lean#L23-L63) proves the transfer from the project’s formulation. Every larger finite set contains a subset of size $n+1$. Since the proposed value is positive and the infimum of the empty set of natural numbers is zero, an equality with that infimum also proves that a universal bound exists.

## 2. Check the assumptions

[The proof application](Audit117.lean#L4-L6) has no parameter. It must produce the reader’s exact statement. This matters because even a proof of $P\Rightarrow Q$ with no extra axioms would still require a proof of $P$ to establish $Q$.

The project uses the following chain.

| Location | Role |
| --- | --- |
| [Classification statement](../Erdos117Exact.lean#L22811-L22815) | Defines the input for finite nonsolvable simple groups of clique number at most 44. |
| [Simple group argument](../Erdos117Exact.lean#L30982-L31010) | Invokes the formal CFSG and establishes the stronger conclusion $S\cong A_5$. |
| [Discharge of the input](../Erdos117Exact.lean#L31012-L31016) | Supplies a theorem of type `SmallSimpleClassification117`. |
| [Conditional table](../Erdos117Exact.lean#L36055-L36058) | Derives the formula using that input. |
| [Final application](../Erdos117Exact.lean#L36150-L36156) | Passes the proved result to the conditional table. The mathematical hypothesis is $1\le n$. |

The [axiom check](Audit117.lean#L8-L19) inspects the dependencies of `Reader117.checked` and fails on any axiom beyond `propext`, `Classical.choice` and `Quot.sound`. A temporary classification parameter fails the type check. Introducing a fresh axiom to supply the parameter fails the axiom check.

## 3. Run the checks

From the extracted project folder, run

```sh
python3 scripts/verify.py
```

The script compiles the target separately and puts the freshly compiled proof module first on Lean’s search path. Inspect `target.log`, `audit.log` and the final `verified.txt` in the printed run directory.

To check the type and axioms independently of the Python verifier, use Bash on macOS or Linux from the project root.

```sh
lake exe cache get
bash review/review.sh
```

The Bash command builds the Lake module and checks the reader files. It may repeat a long build. It does not perform the Python verifier’s input, revision or 962-report checks. To use your own copy, place the two Lean files and `review.sh` together outside the project and invoke that script by its path from the project root.

A successful check requires exit status zero and a report for `Reader117.checked`. It assumes a trusted Lean installation and dependencies. It establishes a mathematical statement, while the [dependency test](../docs/proof.md#scope-of-the-formalization) separately checks selected steps in the paper’s argument.

See the [verification record](../docs/verification.md) for which checks have actually run. No pre-generated success marker is included.
