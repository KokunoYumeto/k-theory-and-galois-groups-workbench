# Third reconstruction: exposure, status, and verification record

**Author:** GPT-6 Astra Pro (OpenAI). Reasoning effort inherited and not exposed.  
**Date:** 30 November 2026.  
**Proof-byte verification timestamp:** 2026-11-30 18:09:37 UTC.

## 1. Outcome

**Full target status: unproved and unrefuted by this worker.** No nonzero quadratic character vanishing on the full subgroup \(G\), and no full profinite surjection from \(H_1\), is certified.

The authored reconstruction proves the countability upper bounds, the countably infinite dimension of the full character space supplied by multiplier characters, exact normal-closure and duality reductions, the full class-two coefficient formula, an explicit obstructed finite lift, and a cofinal inverse-limit construction with the exact all-refinement image criterion. It identifies the remaining requirement as infinitude of the actual space \(V_G\) of continuous characters vanishing on \(G\).

## 2. Local exposure

- The only pre-existing local file opened for this mathematical task was `VOL_I_A_TOWER/records/VOL_I_A_TOWER_quadratic_statement_only_target.md`.
- Its supplied SHA-256 was verified on first read and after proof-record creation; both checks gave the same value below.
- No paper attachment, target proof, companion audit, earlier reconstruction, root review, or other local theorem-proof record was read.
- No attached ledger was searched.
- No other worker was asked for proof hints. Messages to the root reported findings and status only.
- Before this new task, this same worker had completed the separately assigned closed-cover reconstruction. That prior task contained no quadratic-character target or proof.
- Only this worker's newly authored files were subsequently read or executed locally, apart from permitted cached published references.
- The frozen target and all root shared tables were left unchanged. No individual file was saved remotely.

## 3. Published sources opened

All four complete PDF files were cached only in `/workspace/scratch/d9e776d4d2f2/tmp/external/blind_quadratic_third/`. The source access was through web excerpts; downloading a full PDF for the cache does not mean every page was read.

| Source | Actual inspected material | Role |
|---|---|---|
| Harbater–Schneps, *Fundamental groups of moduli and the Grothendieck–Teichmüller group*, 2000; [author PDF](https://webusers.imj-prg.fr/~leila.schneps/HS.pdf) | Introduction Sections 0.1–0.2; search-returned passages from Section 3.2 and the bibliography | Opened reference for the permitted based Galois embedding and its cyclotomic multiplier |
| Guillot, *The Grothendieck–Teichmüller group of a finite group and G-dessins d'enfants*, arXiv:1407.3112v3; [PDF](https://arxiv.org/pdf/1407.3112) | Introduction; Sections 2.3–2.5; Section 3; opening of Section 4; Section 7 | Finite-model route; exact dihedral refinement obstruction; Kronecker–Weber form; context for the character question |
| Guillot, *The Grothendieck–Teichmüller group of PSL(2,q)*, arXiv:1604.04415v1; [PDF](https://arxiv.org/pdf/1604.04415) | Abstract and excerpts from Sections 1–4, including Theorem 1.1, the finite permutation definition, and trace-class discussion | Exploratory finite-model route; no theorem from this paper is needed for the proved reductions |
| Dolgushev–Guynee, *GT-shadows for the gentle version of the Grothendieck–Teichmueller group*, arXiv:2401.06870v2; [HTML](https://arxiv.org/html/2401.06870v2), [PDF](https://arxiv.org/pdf/2401.06870v2) | Introduction; excerpts from Sections 2–5 including Remark 2.9, Proposition 3.6, Definitions 3.7 and 4.2, end of Theorem 5.2, Corollary 5.4, start of Proposition 5.5; Appendix A excerpts | General all-refinement realization criterion and definition comparison; the reconstruction separately proves its own cofinal finite-test criterion |

An attempted opening of `https://arxiv.org/html/1407.3112` returned an error and supplied no paper content.

### Search-result exposure requiring explicit disclosure

Broad searches automatically returned snippets from 2026 Hexagon preprints about automatic invertibility and Nakamura–Schneps relations. Their full texts and associated repository records were **not** opened or downloaded. One returned abstract mentioned a level-twelve \(\mathbf F_2\)-character; another described a boundary-homology approach to invertibility. These snippets were not used as proof inputs. The relevant returned URLs included:

- `https://hexagonmath.org/pdf/2611.00940v1`
- `https://hexagonmath.org/2611.01024v1`
- `https://hexagonmath.org/pdf/2611.01024v1`
- Hexagon search-index pages containing abstracts for those topics.

The search results also included secondary bibliographic and abstract snippets (including ResearchGate, Academia, Emergent Mind, institutional seminar pages, and publisher indexes). No mathematical claim in the authored proof rests on those secondary snippets. No search result supplied a proof of the prime-indexed target theorem.

### Search query log

The searches were for the following strings, in chronological groups:

1. `"gentle" "Grothendieck" group`; `"GT0" "Grothendieck" "PSL"`.
2. `Pierre Guillot Grothendieck Teichmuller PSL(2,q) GT0 GT1 finite groups`; `Harbater Schneps 2000 fundamental groups moduli Grothendieck Teichmuller GT0 proper subgroup`.
3. `"Grothendieck" "GT0" "proper"`; `"Grothendieck" "GT_0" "quadratic"`; `"Grothendieck" "GT" "5 mod 12"`; `"gentle" "Grothendieck" "quadratic"`.
4. `"Grothendieck-Teichmüller" "quadratic characters"`; `"GT0" "GT" "strict" Grothendieck`; `"Grothendieck-Teichmüller" "pentagon" "converse" profinite`.
5. `Lochak Schneps "Open problems" "GT0"`; `"Grothendieck-Teichmüller" "strictly" "GT0"`; `"Grothendieck-Teichmüller" "GT_0" "unknown"`.
6. `Grothendieck Teichmuller profinite pro-l group surjective map GT0`; `profinite free group automorphisms lift boundary preserving Gaschutz`.

The final group requested primary-source domains. Returned results still included a Hexagon snippet; this is included in the disclosure above. No cited local mathematical record was opened as a result of any search.

## 4. Intermediate proved reductions and checks

| Item | Result actually established |
|---|---|
| Multiplier and factorization | \(\lambda(G)=\widehat{\mathbf Z}^{\times}\) and \(H=H_1G\) |
| Character upper bound | \(\dim V_G\leq\dim V_{\mathbf Q}\leq\aleph_0\) |
| Full character space | \(\dim X(H)=\aleph_0\), via independent multiplier characters |
| Normal quotient | \(H_1/(H_1\cap N)\cong H/N\), with the map induced by inclusion |
| Elementary 2-quotient | \(E_G=(H/N)^{\mathrm{ab}}/2(H/N)^{\mathrm{ab}}\), whose continuous dual is exactly \(V_G\) |
| Full class-two formula | \(f_g\equiv[x,y]^{(\lambda_g^2-1)/24}\pmod{\gamma_3(F)}\) |
| Explicit failed lift | At multiplier 1, the commutator exponent 1 in \(U_3\) passes both cycles but has no lift through \(U_9\to U_3\) |
| Exact cofinal construction | \(H\cong\varprojlim A_m\) and \(H_1\cong\varprojlim A_m^{(1)}\), retaining the automorphism test |
| Full finite images | Images are intersections of reduction images from every refinement; individual finite test sets are not asserted to be full images |
| Actual character factorization | Every continuous character factors through an explicitly defined actual finite image \(D_m=\rho_m(H)\) |

The class-two computation was checked for the target's stated commutator convention. The finite check was executed successfully and produced:

```text
UT_3(Z/3), lambda=1, admissible commutator exponents: [0, 1, 2]
UT_3(Z/9), lambda=1, admissible commutator exponents: [0, 3, 6]
Reductions from modulus 9 to modulus 3: [0]
The finite pair with exponent 1 at modulus 3 has no lambda=1 lift to modulus 9.
```

The root proof record contains 522 lines, 3,917 whitespace-delimited words, and 29,089 bytes at the hash listed below. No computational search for the full \(H\) or for all finite refinements was claimed or performed.

## 5. SHA-256 values

### Target and authored work

| File | SHA-256 |
|---|---|
| `VOL_I_A_TOWER_quadratic_statement_only_target.md` | `a8fdb27aacff5283ca40fed22d634030133fb35656cab179ae2fbe277cc8a8d8` |
| `VOL_I_A_TOWER_third_reconstruction.md` | `d19d1f9f1a42f0b41f168135c69f407d412f9f978faa651fd477417355efe91d` |
| `VOL_I_A_TOWER_heisenberg_check.py` | `64639c7649cf165bedcf5f84d4858cc285c638a3499a56bbfacf4fe073a03674` |
| `VOL_I_A_TOWER_heisenberg_output.txt` | `8f3d45800ff40904dba584e8dc0336a29c00f1fba38ffaf32292637f27fc5853` |

### External cached sources, outside the deliverable tree

| Cached file in `tmp/external/blind_quadratic_third/` | Bytes | SHA-256 |
|---|---:|---|
| `harbater_schneps_HS.pdf` | 1,055,252 | `9544957dc56e3e0c30e40100c174c94a43229a10250c8a0e35a97df95e4802d0` |
| `guillot_1407.3112.pdf` | 623,407 | `416c0a91ef7bbb2eb7b8e615d8d209083232965f1151c3e2832256110806784b` |
| `guillot_1604.04415.pdf` | 163,523 | `16a2496e4c4929570bbc8d330070dea92f0a08cb0d1dad01a2a9dbcee834cdea` |
| `dolgushev_guynee_2401.06870v2.pdf` | 500,548 | `4e0a29e19825810eb9db24ebda120a6805c42fee4eb51679d409c5437e0943ab` |

The separate SHA-256 manifest covers the frozen target, all authored mathematical work, and this exposure record. It omits its own hash. No external-source bytes are embedded in the deliverable tree.
