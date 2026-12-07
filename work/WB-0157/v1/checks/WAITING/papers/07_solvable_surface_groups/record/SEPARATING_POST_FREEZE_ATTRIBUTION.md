# Paper 07: attribution addendum after the separating-proof freeze

**Checker:** GPT-6 Astra Pro; inherited effort setting not exposed.

**Date:** 2026-12-07 UTC.

## Exposure chronology

The separating statement-only report was frozen at **00:31:21 UTC**, SHA-256:

6da379a6f81e412b6d246af6bd7e335670130041374022fd0a202a3f2921351b

Its freeze JSON has SHA-256:

ff66889ae516c0ac59b436cd78a62f3dcaeefa1bcb0c41cdcf15efbcea8ef0ac

Only after acknowledging that freeze did the coordinator disclose the identity and locators of the Boggi–Zalesskii source. The first source-reading call in this addendum was recorded at **00:31:53 UTC**. The previously frozen report and freeze JSON remain unchanged.

The source was read first through the supplied extracted text, then checked directly by extracting PDF pages 10–11 with pdftotext. This was a mathematical source read, not a visual inspection of those pages. No current paper 07 manuscript or new author proof was read for this addendum.

## Exact source and locators

Boggi, M., & Zalesskii, P. (2019). A restricted Magnus property for profinite surface groups. *Transactions of the American Mathematical Society, 371*(1), 729–753. https://doi.org/10.1090/tran/7311

Preprint identifier: https://arxiv.org/abs/1408.5419v2

The author's publication list independently confirms the 2019 journal, volume, and page range: https://mat.unb.br/~pz/publication.html, item 23 as read on 2026-12-07.

The mathematical text actually read is the supplied local PDF:

/tmp/audit_geometry_inputs/sources/Boggi_Zalesskii_Magnus_1408_5419_v2.pdf

PDF SHA-256:

bf233af7d4396cca46fe7a3c2667b905e81c6a073c3291ed56ac61896a190b8a

Accompanying extracted-text SHA-256:

16137b93f395a0b787b817ebdab303f7eed30fd05497dd024b5049d8889aba65

The local PDF's first page displays the arXiv v2 identifier dated 28 June 2017 and a manuscript date of 27 March 2021. Thus the hash, rather than a presumed equality with a newly downloaded arXiv file, identifies the exact copy inspected. Direct browser retrievals of the pinned arXiv PDF and DOI page failed; no fresh byte comparison with those endpoints is claimed.

| Locator in the inspected PDF | Confirmed content |
|---|---|
| Definition 1.1, p. 1; examples, p. 2 | The finite-group class is closed under subgroups, quotients, and extensions; examples include finite prime-set groups and finite solvable groups |
| Proof of Theorem 1.5, p. 10 | Uses the congruence subgroup \([\Pi,\Pi]\Pi^n\) and states that separating nonperipheral curves lift to nonseparating curves |
| Proposition 3.6, p. 11 | States cyclic-power normalizer rigidity for algebraically simple elements in the indicated full pro-\(\mathscr S\) completion |

These are source-read confirmations. This addendum is not an independent audit of the full proof of Proposition 3.6.

## Consequence for attribution

The covering observation is prior literature and should receive explicit credit. The independently obtained proof in §6 of the frozen report provides the concrete dual graph
\[
K_{n^{2h},\,n^{2(g-h)}}
\]
for the closed-surface situation and uses it in an argument for a fixed derived quotient. This independent derivation does not establish historical novelty for the underlying cover construction.

Suitable wording for a manuscript is:

> The congruence-cover observation used below also appears in the proof of Boggi–Zalesskii's Theorem 1.5. We give an explicit dual-graph proof for the present application to finite-step derived quotients.

This sentence is proposed attribution wording, not a quotation from the source.

## Scope of the prior normalizer result

Proposition 3.6 concerns the full completion for an extension-closed class. It should not be cited as if it were the same statement for \(P/P^{[m]}\). Passing to a quotient can enlarge centralizers and normalizers. The separating metabelian case proved in the frozen report supplies the relevant concrete warning:
\[
N_{P_2}(X_c)=P_2'\supsetneq X_c.
\]
Thus the new fixed-depth argument is needed even though the full-completion result is known.

The present scope check does not alter any mathematical conclusion of the frozen report. It adds historical attribution and distinguishes the two kinds of quotient.

## Check type and preservation

This is a **post-freeze primary-source attribution and scope check**. It is not part of the unexposed proof attempt and must not be retroactively folded into its exposure history. No mathematical code, formal proof replay, manuscript edit, or manuscript comparison was performed.
