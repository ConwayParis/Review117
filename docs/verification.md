# Verification record

[Overview](../README.md) · [Proof guide](proof.md) · [Independent audit](../review/README.md) · [Verification script](../scripts/verify.py)

**A full build of the current source remains unverified.** Two earlier runs on the original project tested different parts of the argument. The table below separates the results by scope.

| Run | Input | Evidence |
| --- | --- | --- |
| Lean 4.35.0 with CFSG | Original prefix through line 31,032 | [890 reports](reference-axioms.txt) covering the four ranges separately |
| Lean 4.34.1 with Mathlib | Additional argument with a classification parameter | [72 reports](conditional-axioms.txt) and the conditional type |
| Lean 4.35.0 with CFSG | All 36,156 lines plus the independent statement | Pending |

The extracts preserve the original declaration order and axiom lists, with names updated to match the current source. They omit the original run metadata. The digests below verify the distributed files but cannot authenticate a historical run.

## Reference build with the CFSG

The original prefix established the following results. Line numbers refer to this edition.

| Range | Declaration in the namespace `Erdos117` |
| --- | --- |
| $n=1$ | [`erdos117H_one`](../Erdos117Exact.lean#L170) |
| $n=2$ | [`erdos117H_two`](../Erdos117Exact.lean#L187) |
| $3\le n\le 8$ | [`erdos_117.variants.profile_small`](../Erdos117Exact.lean#L30170) |
| $n\ge 9$ | [`erdos_117.variants.profile_exact`](../Erdos117Exact.lean#L31019) |

The [classification input](../Erdos117Exact.lean#L22811) allows $A_5$ or $\mathrm{PSL}_2(7)$ for a finite nonsolvable simple group of clique number at most 44. The [CFSG argument](../Erdos117Exact.lean#L31012) proves the stronger conclusion that the group is isomorphic to $A_5$. The large-range theorem above thus has only the numerical assumption $9\le n$.

The original run used precompiled CFSG dependencies. A new run may need to build them locally.

## Article-based argument

The [final declaration](../Erdos117Exact.lean#L36150-L36156) supplies the proved result `simple_classification_44_117`. The additional argument has been tested separately on Lean 4.34.1 using Mathlib. In that test a parameter of type `SmallSimpleClassification117` stood in for the classification proof.

| Local check | Evidence |
| --- | --- |
| Shared base | 859 axiom reports, overlapping the reference build |
| Argument and application with the parameter | [72 axiom reports and the exact conditional type](conditional-axioms.txt) |
| Proof dependencies | 32 required declarations present, 16 excluded declarations absent |
| Kernel replay | `leanchecker` accepted the base and conditional modules |

Those 72 reports count named declarations. Seven of their types mention the classification input directly in the local test, including the final application. A separate reduction involving a bound of 57 is outside the dependency chain of the numerical theorem. The result used in Section 6.2 only requires the bound of 44.

The two report files describe different Lean environments. The sum of the two counts cannot establish that the entire source compiled together.

## Earlier tests of the independent statement

[Target117.lean](../review/Target117.lean) compiled with Mathlib on Lean 4.34.1. A test with the conditional theorem failed the reader’s type check as expected. A separate test providing an extra axiom failed the axiom check by name. Allowing an explicit parameter in a test-only statement confirmed that the mathematical transfer works.

On Lean 4.35.0 a small test project exercised the integrated runner. It accepted the clean test proof and rejected both an extra premise and an extra axiom. The test also confirmed that the runner imports the newly compiled module even when Lake has a different cached copy. The [unconditional check](../review/Audit117.lean) against the complete project still requires a successful full run.

## Reproduce the checks

Run these commands from the extracted project folder with Python 3.9 or later.

```sh
python3 scripts/verify.py --source-only
python3 scripts/verify.py
```

The offline command compares the SHA-256 digests of the proof, reference prefix, two reader files, archived report extracts, Lean version, Lake configuration and dependency manifest. It checks the archived reports against their respective declaration lists and scans the pinned proof for placeholders. This command does not run Lean.

| Input | Size in bytes | SHA-256 |
| --- | ---: | --- |
| Current source through line 31,032 | 1,483,880 | `027207842fd167a32b205f59d1a2b3c3fad8286883e204f997fd0a68af7762d2` |
| Complete source | 1,713,492 | `3e45ca9f94d9677d3b808fb626ad6968ea56282b7be0df15fb4cb54458ece613` |

Start the full check in a fresh extraction. It requires Lean 4.35.0, Git and the revisions in [lake-manifest.json](../lake-manifest.json). The verifier checks the commit and tracked files of each dependency after fetching the cache and again after the audit. The check does not cover untracked files or independently authenticate compiled caches.

| Stage | Acceptance criterion | Log in the run directory |
| --- | --- | --- |
| Inputs and toolchain | Exact pinned inputs and Lean version | Terminal output |
| Dependencies | Cache fetched and revisions checked | `cache.log` |
| Imports | The required modules, including CFSG, build successfully | `imports.log` |
| Complete Lean source | 962 named reports and all 48 dependency checks pass | `proof.log` |
| Reader’s theorem | The independent statement compiles and `Reader117.checked` passes its axiom check | `target.log` and `audit.log` |

The verifier allows only `propext`, `Classical.choice` and `Quot.sound` in the axiom reports. A fresh directory under `verification/` contains the logs. The verifier writes `verified.txt` only after every stage passes. When reporting a result, quote the digest in that file. Check logs for local paths and account names before sharing them.

## Working on the proof

The verifier checks the exact distributed inputs. To compile a modified copy of the project and test it against the reader’s statement on macOS or Linux, run

```sh
lake exe cache get
bash review/review.sh
```

Run one installation at a time. While Lake is fetching CFSG, a second Lake process in the editor may encounter a Git lock. Let the active checkout finish, then restart the Lean server. A later build can reuse the contents of `.lake`.
