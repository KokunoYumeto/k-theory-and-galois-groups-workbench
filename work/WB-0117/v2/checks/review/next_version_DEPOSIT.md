# Boundary K-theory of semilocal adele spaces, after Connes and Consani

## Edition and earlier work

Paper VIII. Prepared next version 2612.00157v2; it replaces 2612.00157v1 upon public deposit. This metadata sheet does not claim that a public deposit has occurred. The final edition is the reviewed next_version directory identified below, not the historical papers directory.

The title date field is empty; the full Method note below records the 3 December 2026 revision. No printed date is supplied here.

Source directory: `REVIEWS/2612.00157/next_version`. Main source: `paper.tex`.

## Abstract — verbatim current source

```latex
For the semilocal adele spaces of Connes and Consani, the connecting homomorphism before quotienting by compact units is the negative sum of pullbacks from the local boundary orbits to the norm-one idele classes. This formula holds over every number field. With all places present the map is onto in both degrees, and the two middle groups are torsion-free. Over the rationals, finitely many primes give a different answer. An integral presentation determines the full extension for $K_1$, which never splits for two or more primes. At $2,3,5$ the boundary kernel has rank seven and its cokernel has torsion $\Z/2\oplus\Z/4$. The multiplicity of a nontrivial character in the kernel is the positive part of its imprimitive order of vanishing at zero minus one. The odd classes detect relations involving $p$-adic logarithms. GPT-6 Astra (OpenAI), ChatGPT Pro mode, and Claude Opus~5.5 (Anthropic) at effort max produced and checked the mathematics. No human has checked it.
```

## Subject and keywords

**Subject:** Operator K-theory; arithmetic crossed products; class field theory.

**Keywords:** semilocal adeles; connecting maps; compact unit fibres; integral coinvariants; Frobenius; Dirichlet characters.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Note on method and provenance}

The project began with a conversation in the Gemini app with Gemini 2.5 Pro. Gemini 2.5 Deep Think, in Deep Think mode, wrote the first papers in November 2025; versions were deposited on Zenodo under the name HI-AI from 6 November 2025 and later withdrawn. A GPT-5-series Pro model in ChatGPT Pro mode, at reasoning effort ultra, extracted algebraic material in March 2026. Further unpublished notes were written by GPT-5-series Pro models in that mode and effort during April--July 2026; the operator-algebra workbench was developed by Codex runs at reasoning effort ultra during August--September 2026. Comparison notes of November 2026 were written by Claude Opus~5.5 at effort max, with consultations by Claude Fable~5.2 at effort max and Claude Opus~5.5 at effort high. That work did not know the earlier paper of Faul, Goswami, Joubert and Manuell.

The mathematics of this paper, except Theorems~\ref{thm:middle}, \ref{thm:allplaces} and~\ref{thm:characters}, was found and the text written by a run of GPT-6 Astra (OpenAI), ChatGPT Pro mode, of 24 to 26 November 2026, with statement-first re-proofs by separate instances of the same model. Theorem~\ref{thm:middle} and Section~\ref{sec:middle} were found, proved and written by Claude Opus~5.5 (Anthropic) at effort max on 1 December 2026; the splitting of the sequence was a question of the run's text. Theorems~\ref{thm:allplaces} and~\ref{thm:characters} and Section~\ref{sec:global} were found, proved and written by Claude Opus~5.5 (Anthropic) at effort max on 1 December 2026, in another session, after a reading of the whole paper; a program in the records compares the rank of $\delta_P$ with the count of characters in nineteen cases. They were read independently, with every step redone, by Claude Opus~5.5 (Anthropic) at effort max in a third session the same day, which also recomputed the Smith forms of the matrix $D$ for ten sets of primes from the definitions. The abstract, the overview and the section on questions were adapted. Before posting, on 1 December 2026, Claude Opus~5.5 (Anthropic) at effort max followed every proof of the run's text, opened Connes and Consani's Section~5, and checked with a program of its own: the index, order and denominator formulas of Theorem~\ref{thm:indices} for forty-seven pairs, the matrix $D$ and its Smith factors for $\{2,3,5\}$ at two levels, the row lattice of the proof, the kernels and torsion of the finite matrices of Theorem~\ref{thm:presentation} at eight levels; and, for Section~\ref{sec:middle}, the norm relation, the criterion for $-1\in H_p$, the torsion of the odd cokernels, the pairing formula \eqref{eq:pairing} at six hundred points, the logarithms of Lemma~\ref{lem:logs}, the criterion for three primes in eleven sets, and the example of Remark~\ref{rem:logs} modulo $7$ and $49$. Theorem~\ref{thm:middle} and Section~\ref{sec:middle}, with the parts of Sections~5 and~6 they use, were read a second time, independently, by Claude Opus~5.5 (Anthropic) at effort max in another session on 1 December 2026. No human has checked the mathematics or the text; nothing in it is formalized. The text and the programs are dedicated to the public domain under CC0~1.0. The records are in the \href{\workbenchurl}{K-theory and Galois groups workbench}; their index is \href{\recordurl}{Mathematics Workbenches}. On 3 December 2026 GPT-6 Astra (OpenAI), ChatGPT Pro mode, reviewed the posted paper against its source, checked the arithmetic examples and revised the local reciprocity, character, topology and stabilization arguments.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `REVIEWS/2612.00157/next_version/paper.tex`.

```latex
\begin{thebibliography}{99}
\bibitem[Barlak, Omland, and Stammeier(2018)]{BOS} Barlak, S., Omland, T., \& Stammeier, N. (2018). On the $K$-theory of $C^*$-algebras arising from integral dynamics. \emph{Ergodic Theory and Dynamical Systems, 38}(3), 832--862. \url{https://arxiv.org/abs/1512.04496}

\bibitem[Blackadar(1998)]{Blackadar}
Blackadar, B. (1998). \emph{$K$-theory for operator algebras} (2nd ed.). Cambridge University Press. Author's electronic text: \url{https://www.bruceblackadar.com/Mathematics/book6.pdf}.

\bibitem[Brown, Green, and Rieffel(1977)]{BGR}
Brown, L. G., Green, P., \& Rieffel, M. A. (1977). Stable isomorphism and strong Morita equivalence of $C^*$-algebras. \emph{Pacific Journal of Mathematics, 71}(2), 349--363. \url{https://doi.org/10.2140/pjm.1977.71.349}.

\bibitem[Bruce and Takeishi(2025)]{BT}
Bruce, C., \& Takeishi, T. (2025). On the $C^*$-algebra associated with the full adele ring of a number field. \emph{Journal of Noncommutative Geometry, 19}(2), 383--399. \url{https://doi.org/10.4171/jncg/613}. arXiv version: \url{https://arxiv.org/abs/2209.10857}.

\bibitem[Connes and Consani(2025)]{CC}
Connes, A., \& Consani, C. (2025). \emph{Knots, primes and class field theory}. arXiv:2501.06560v1. \url{https://doi.org/10.48550/arXiv.2501.06560}.

\bibitem[Connes and Consani(2026a)]{CCpub}
A. Connes and C. Consani, \emph{Knots, primes and class field theory}, Contemp. Math. 842 (2026), 105--132, \S4.3--4.4. \url{https://alainconnes.org/wp-content/uploads/Knotsprimes-and-class-field-theory2026-published.pdf}.

\bibitem[Connes and Consani(2026b)]{CCJac}
A. Connes and C. Consani, \emph{On the Jacobian of $\overline{\mathrm{Spec}\,\Z}$}, \S7.3, Theorem~7.7. \url{https://arxiv.org/abs/2602.15941}.

\bibitem[Connes, Consani, and Marcolli(2007)]{CCM}
Connes, A., Consani, C., \& Marcolli, M. (2007). \emph{The Weil proof and the geometry of the adeles class space}. arXiv:math/0703392v1. \url{https://arxiv.org/abs/math/0703392}.

\bibitem[Faul, Goswami, Joubert, and Manuell(2024)]{FGJM}
Faul, P. F., Goswami, A., Joubert, G., \& Manuell, G. (2024). \emph{The case for inverse semirings}. arXiv:2411.12318. \url{https://arxiv.org/abs/2411.12318}.

\bibitem[Fuchs(1970)]{Fuchs}
Fuchs, L. (1970). \emph{Infinite abelian groups} (Vol.~I). Academic Press.

\bibitem[Green(1977)]{Green}
Green, P. (1977). $C^*$-algebras of transformation groups with smooth orbit space. \emph{Pacific Journal of Mathematics, 72}(1), 71--97. \url{https://doi.org/10.2140/pjm.1977.72.71}.

\bibitem[Guo, Proietti, and Wang(2024)]{GPW}
Guo, H., Proietti, V., \& Wang, H. (2024). A geometric Elliott invariant and noncommutative rigidity of mapping tori. \emph{Journal of Functional Analysis, 287}(11), 110625. \url{https://doi.org/10.1016/j.jfa.2024.110625}. arXiv version: \url{https://arxiv.org/abs/2207.06840v2}.

\bibitem[Kubota and Takeishi(2020)]{KT}
Kubota, Y., \& Takeishi, T. (2020). Reconstructing the Bost--Connes semigroup actions from K-theory. \emph{Advances in Mathematics, 366}, 107070. \url{https://doi.org/10.1016/j.aim.2020.107070}. arXiv version: \url{https://arxiv.org/abs/1709.03281}.

\bibitem[Laca and Raeburn(1999)]{LR}
M. Laca and I. Raeburn, \emph{The ideal structure of the Hecke $C^*$-algebra of Bost and Connes}, Lemma~3.2 and Proposition~3.3. \url{https://arxiv.org/abs/math/9911134}.

\bibitem[Mazur and Rubin(2013)]{MR}
B. Mazur and K. Rubin, \emph{Refined class number formulas for $\mathbb G_m$}, arXiv:1312.4053 (2013). \url{https://arxiv.org/abs/1312.4053}.

\bibitem[Meyer(2003)]{MeyerK}
Meyer, R. (2003). \emph{The cyclic homology and K-theory of certain adelic crossed products}. arXiv:math/0312305. \url{https://arxiv.org/abs/math/0312305}.

\bibitem[Milne(2020)]{Milne}
J. S. Milne, \emph{Class Field Theory}, version 4.03 (2020). \url{https://www.jmilne.org/math/CourseNotes/CFT.pdf}.

\bibitem[Tate(1984)]{Tate}
Tate, J. (1984). \emph{Les conjectures de Stark sur les fonctions $L$ d'Artin en $s=0$} (Progress in Mathematics, Vol.~47). Birkh\"auser.

\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
