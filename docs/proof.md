# Reading the proof

[Overview](../README.md) · [Independent audit](../review/README.md) · [Verification record](verification.md)

Start at [the final declaration](../Erdos117Exact.lean#L36150). Its proof applies [`article_table_of_simple_117`](../Erdos117Exact.lean#L36055) to [`simple_classification_44_117`](../Erdos117Exact.lean#L31012). The former assembles the numerical argument. The latter supplies the simple-group result used in Section 6.

## What the proof counts

Write $\omega(G)$ for the largest size of a pairwise noncommuting set and $a(G)$ for the least number of abelian subgroups covering $G$. The problem asks for the maximum of $a(G)$ subject to $\omega(G)\le n$. Every abelian subgroup meets such a set in at most one point. A large noncommuting set therefore gives a lower bound on any cover.

Lean expresses [the clique constraint](../Erdos117Exact.lean#L48) and [the existence of a cover](../Erdos117Exact.lean#L65) directly. The [definition of the profile](../Erdos117Exact.lean#L71) quantifies over groups with no finiteness assumption.

## How the bounds meet

1. **Pass to a finite group.** Section 1 builds an isoclinic finite representative. Compatibility of the commutator maps lets the proof transfer the clique and cover bounds in both directions.
2. **Construct sharp examples.** In Section 3, the $q+1$ lines in a two-dimensional space over $\mathbf F_q$ give a clique and a cover for $\mathrm{UT}_3(\mathbf F_q)$, for $q=2,3,4,5$. For $n=7,8$, a four-dimensional symplectic space over $\mathbf F_3$ gives the exceptional value 10. The proof rules out eight disjoint lines on the quadric $Q(4,3)$. Binary symplectic spaces give the lower bound for $n\ge 9$.
3. **Bound nilpotent groups.** The coset arguments in Section 2 are used in Sections 4 and 5. The proof studies a scalar commutator form, treats its radical, then combines the estimates over the Sylow subgroups.
4. **Bound nonnilpotent groups.** Section 6 uses centralizer descent from clique bound 45 upwards. Up to 44, the nonsolvable case uses the classification of finite simple groups. An affine quotient and its kernel and complement control the remaining cases.
5. **Return to arbitrary groups.** Section 7 applies the finite upper bound to the representative, transfers the cover back and uses the sharp examples to prove equality.

## Section index

Each declaration links to the [single build file](../Erdos117Exact.lean). The line numbers work offline in a source archive. The sections follow the paper’s order, while the build file puts prerequisites before their uses.

| § | Paper section | Declaration in the build file | Line |
| --- | --- | --- | ---: |
| 1 | Introduction | [`article_finite_isoclinic_117`](../Erdos117Exact.lean#L32135) | 32135 |
| 2 | Cliques and covers in cosets | [`abelian_coset_width_and_cover`](../Erdos117Exact.lean#L740) | 740 |
| 2.1 | Lifting a subgroup cover | [`lift_cover_index_bound_117`](../Erdos117Exact.lean#L2381) | 2381 |
| 2.2 | Adding widths across fibres | [`cover_from_cyclic_fibre_widths_117`](../Erdos117Exact.lean#L1498) | 1498 |
| 2.3 | Centralizers in a narrow coset | [`fibre_partition_117`](../Erdos117Exact.lean#L20555) | 20555 |
| 3 | Symplectic geometry and the sharp examples | [`symplectic_clique_exists_117`](../Erdos117Exact.lean#L3680) | 3680 |
| 3.1 | Groups attaining the bounds | [`article_lower_117`](../Erdos117Exact.lean#L32529) | 32529 |
| 4 | The scalar quotient of a p-group | [`article_nilpotent_all_cover_117`](../Erdos117Exact.lean#L34280) | 34280 |
| 4.1 | The quotient given by one commutator form | [`scalar_rank_two_profile_117`](../Erdos117Exact.lean#L3419) | 3419 |
| 4.2 | Adding the widths of the fibres | [`symplectic_weight_average_117`](../Erdos117Exact.lean#L3784) | 3784 |
| 4.3 | Odd primes | [`ternary_profile_117`](../Erdos117Exact.lean#L10623) | 10623 |
| 5 | Binary groups and the equality model | [`binary_eight_alternatives_117`](../Erdos117Exact.lean#L7130) | 7130 |
| 5.1 | A nonabelian radical | [`binary_nonabelian_profile_117`](../Erdos117Exact.lean#L11156) | 11156 |
| 5.2 | An abelian noncentral radical | [`article_lemma_5_2_117`](../Erdos117Exact.lean#L34215) | 34215 |
| 5.3 | Central radicals | [`binary_central_profile_117`](../Erdos117Exact.lean#L14316) | 14316 |
| 5.4 | Products of Sylow subgroups | [`nilpotent_profile_by_sylow_117`](../Erdos117Exact.lean#L9355) | 9355 |
| 6 | Abelian covers of nonnilpotent groups | [`article_proposition_6_1_117`](../Erdos117Exact.lean#L35992) | 35992 |
| 6.1 | Centralizer descent for large clique numbers | [`pair_descent_117`](../Erdos117Exact.lean#L17931) | 17931 |
| 6.2 | Nonsolvable groups with N ≤ 44 | [`article_structure_44_117`](../Erdos117Exact.lean#L34322) | 34322 |
| 6.3 | The affine quotient | [`article_affine_cost_117`](../Erdos117Exact.lean#L34865) | 34865 |
| 6.4 | Abelian kernel and cyclic complement | [`article_affine_abelian_cover_117`](../Erdos117Exact.lean#L35132) | 35132 |
| 6.5 | Nonabelian kernel and cyclic complement | [`article_lemma_6_3_117`](../Erdos117Exact.lean#L35403) | 35403 |
| 6.6 | Nonabelian complement | [`article_nonabelian_complement_117`](../Erdos117Exact.lean#L35907) | 35907 |
| 7 | Attaining the profile | [`erdos_117.variants.profile_numeric_article`](../Erdos117Exact.lean#L36150) | 36150 |

## Scope of the formalization

The target is the numerical formula for $h(n)$. Several general results cited in the paper are proved here in the cases needed for that formula. For example, the partial-spread bound is checked over $\mathbf F_3$ and the structural reduction for nonsolvable groups uses a clique bound of 44. The proof does not require the full classification of groups with clique number at most 57.

The [dependency test](../Erdos117Exact.lean#L36068) follows the proof term of `article_table_of_simple_117`. It checks for 32 dependencies and rules out 16 older ones, including the dihedral witnesses for the small values. This gives a concrete test of which arguments the numerical proof uses. It cannot establish a line-by-line correspondence with the paper.
