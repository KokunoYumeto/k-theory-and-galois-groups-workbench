# External-source corrections encountered in the fresh review

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode. These are narrowly scoped source corrections, not errors introduced by the reconstruction paper. The assertions actually cited by the paper remain valid. No external source text is reproduced here.

## Snowden, *Background on local fields and Kummer theory*, 29 January 2019, page 2, Section 2

The primary author PDF was opened at https://websites.umich.edu/asnowden/teaching/2019/776/cft-01.pdf. Its second page was rendered and visually inspected. Two literal typographical errors occur below the multiplicative-group decomposition.

**Ramification parameter.** For a finite extension of local fields of residue characteristic p, tameness is determined by the ramification index e being prime to p, not by the residue degree f. The printed definition uses f in both the tame and wild alternatives. A concrete contrary control is the unramified quadratic extension Q₂(ζ₃)/Q₂: its pair (e,f) is (1,2), so it is unramified and tame, while the printed rule calls it wild. Conversely Q₂(√2)/Q₂ has (e,f)=(2,1), by the Eisenstein polynomial T²−2, and is wild, while the printed rule calls it tame. Thus replacing f by e is forced in both alternatives.

**Canonical subgroup and quotient.** In the Galois setting, let Lᵘ be the maximal unramified intermediate field and Lᵗ the maximal tamely ramified intermediate field. Restriction gives the exact sequence

\[
1\longrightarrow\operatorname{Gal}(L/L^t)
\longrightarrow\operatorname{Gal}(L/L^u)
\longrightarrow\operatorname{Gal}(L^t/L^u)
\longrightarrow1.
\]

Indeed, an automorphism of L/Lᵘ fixes Lᵗ exactly when it lies in Gal(L/Lᵗ), and every Lᵘ-automorphism of Lᵗ extends to L because L/Lᵘ is finite Galois. Hence wild inertia is canonically a normal subgroup of inertia, and tame inertia is its quotient. The two descriptive roles on the cited page are interchanged. A noncanonical splitting, when available, does not alter this canonical statement.

The coordinator independently read the extraction and the rendered page, and independently checked both concrete field controls and the Galois exact sequence before this record was accepted. This is a targeted check, not an independent discovery. Paper04 uses only the unaffected multiplicative-group decomposition on page 2 and the Kummer arguments on pages 4–5; its mathematical text needs no change for these typos.

## Carlson–Stix, arXiv:2410.22474v2, Proposition 6.16

This previously recorded issue was freshly checked against the supplied machine-readable primary source, label `prop:detect-effect-on-topoi`, especially its final comparison-of-étale-objects paragraph. A morphism between étale objects can fail to be an isomorphism on a constructible locus that is not closed. For X=A¹ over a field, the inclusion X→X⊔D(t) is a morphism between separated étale X-schemes. Its fibre is an isomorphism at t=0 and is not an isomorphism at every nonzero t. Thus its failure locus D(t) is not closed. The finite-field replay gives the corresponding seven-point control.

Constructibility suffices in the source proof: a nonempty constructible subset of a finite-type fibre contains a closed point. Enough normal quasi-sections test every such closed point. Paper04 already proves and uses this corrected constructible-locus argument, and therefore requires no new mathematical repair. This record rechecks a known correction and does not claim that it was first found on 3 December.

## A failed adverse review control is not a source error

The coordinator initially proposed absolute Frobenius as a counterexample to the marked field-faithfulness theorem. That proposal was withdrawn after the finite constant-field slice was checked: the canonical unmarked Frobenius comparison changes the action on constant étale objects, so it is not the required relative comparison with identity structural marking. Over Fₚ², a translated Kummer torsor distinguishes t from tᵖ at two different divisors; for coefficient p the Artin–Schreier character αt gives a nonzero simple-pole discrepancy when α∉Fₚ. The original theorem and its proof remain intact. The failed control and its correction are preserved in the coordinator's frozen statement-first record.
