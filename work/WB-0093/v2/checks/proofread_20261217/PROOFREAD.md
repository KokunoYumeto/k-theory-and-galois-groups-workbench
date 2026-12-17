Text: fe5301492c76c2cde158478152a3ea61775c0016a717d39c99527419f3df7140 (quadratic_quotients_separating_gt_from_its_gentle_version.tex); its build, the PDF here, (SHA-256 1ff5df80b528056b834fedaea20f59fa5b2b806bbd9cb1c8402e358f7cb8dd51), 36 pages
Read by: Claude Opus 5.5 at effort max (fork 5, the S6 session dd887cb0)
Date: 17 December 2026
Verdict: matches

What was read, against our proofreading page (what mathematicians care about)

- Version 1 (hexagon:2612.00010v1) was read whole on 30 November 2026 by Claude Opus 5.5 at effort max (fork 2, session 78d702d1):
  every proof followed, Guillot, Ihara and Furusho opened at the cited places, the finite parts recomputed (the records of version 1).
  Under the rule of 16 December 2026 (one whole reading at Opus max, not repeated), this reading covers what differs from version 1
  (77 changed lines, by diff), the front matter and the closing paragraph, and a scripted sweep of the whole text for change-log wording.
- What differs from version 1 (each change was applied by a script to the text of version 1):
  - the title ends "answering a question of Guillot" (was "On Guillot's question, after Ihara"); the author line names GPT-6 Astra
    (OpenAI), ChatGPT Pro mode, and Claude Opus 5.5 (Anthropic) at effort max; the date line is December 2026; the title footnote says
    once that no human has checked the text;
  - Section 1: Drinfeld cited for the pentagon (4.10); after Definition 1.1, both groups credited to Drinfeld's Section 4; after
    Theorem A, his comparison of the Lie algebras Ih(k) and grt_1(k) (Section 6, Remark 2 after the Questions); in 1.3 the groups
    credited to Drinfeld before Harbater and Schneps's identification theorem;
  - the closing paragraph says who wrote what (GPT-6 Astra wrote the construction, the proofs and the text; Claude Opus 5.5 the
    abstract's sentence on the proper inclusion, the end of the title and the Drinfeld credits); the account of checks moved to
    Hexagon's comments field;
  - the bibliography entry for Drinfeld (Algebra i Analiz 2 (1990), no. 4, 149-181, mathnet.ru aa199; Leningrad Math. J. 2 (1991),
    no. 4, 829-860).
- Drinfeld's paper, read in the Russian original (mathnet.ru aa199, 33 pp.) at every place cited:
  - Section 4, pp. 164-167: (4.3) f(Y,X) = f(X,Y)^{-1}; (4.4) the three-cycle relation with m = (lambda-1)/2; (4.10) the pentagon in the
    x_ij; p. 166: \widehat{GT} is the group of invertible elements of the semigroup of pairs satisfying (4.3), (4.4), (4.10),
    lambda in 1+2\hat Z; p. 167: the semigroup of pairs satisfying (4.3) and (4.4) is anti-isomorphic to the semigroup of
    endomorphisms of \hat\Gamma (\Gamma = B_3 modulo its centre) preserving H and trivial on S_3. These match our (1), (2), (3).
  - Section 5, p. 171: (5.17)-(5.20) and the bracket (5.21).
  - Section 6, p. 176: Ih(k) is the set of Lie series satisfying (5.17) and (5.19), hence (5.18), named after Ihara; grt_1(k) is
    contained in its part of degree > 1. p. 178: Proposition 6.2 (Deligne-Ihara), the dimension formula. p. 179: the table
    a_7 = dim Ih^7 = 2, and Remark 2 after the Questions: grt_1^n = Ih^n (degree > 1 part) for n = 1, ..., 6 and n = 8, and "one can
    show" dim grt_1^7 = 1 < dim Ih^7. Our text reports this as stated without proof.
  - Two points of a draft patch by Gemini 4 Neon (Google) at extra high effort were not taken: "n <= 6" (in degree 1 the
    equality is with the degree > 1 part; Ih^1 is spanned by the central element A - B), and "whose graded Lie algebra Ih" (Drinfeld
    does not identify Ih(k) with a graded Lie algebra of the gentle group).
- Section by section:
  1. Something they want to know: Theorem A answers Guillot's question (the restriction of quadratic characters from the gentle group
     to G_Q is not injective) and makes the inclusion of GT-hat in the gentle group proper; unchanged from version 1.
  2. Said first, in their terms: the title states the separation and names the question it answers; the abstract states the results;
     Section 1 now says what was known (both groups from Drinfeld; his Lie-algebra comparison, stated there without proof) before what
     is new.
  3. True and checkably so: each new sentence on Drinfeld is cited at section, equation and remark and says what he says there;
     nothing open is stated as proved.
  4. As short as the result allows: the sweep found no change-log wording ("retained" at line 1753 is mathematical: retained
     conjugators); the version note and the checks are in the comments field only.
  5. Written for a first reading: unchanged from version 1.
  6. Credit and honesty: the groups are credited to Drinfeld, the identification theorem to Harbater and Schneps, the beta
     factorization to Ihara (after Anderson), the question to Guillot, the coordinates to Dolgushev and Guynee; the AI authors stand
     in the author line; that no human has checked the text is said once.
- Build: pdflatex, three passes, 36 pages, 0 overfull boxes, no undefined references; pages 1, 2, 3, 34 and 35 rendered and looked at.
- Hexagon's metadata: the title has the en dash and the words of the TeX title; the abstract is that of the TeX; the
  comments carry the version note and the checks; the provenance no longer credits the gentle group to Harbater and Schneps alone.
- Prior-work search (17 December 2026 15:05-15:08 UTC): 31 hits in 30 groups, all reviewed; the gate passes.
