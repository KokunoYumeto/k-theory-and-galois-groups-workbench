# Source error found in the characteristic-p review

## ST18-arXiv-v1-density — direct counterexample to Remark 2.8(i)

**Source:** Saïdi, M., & Tamagawa, A. (2017). *A refined version of Grothendieck's anabelian conjecture for hyperbolic curves over finite fields*, arXiv:1708.08773v1. The work was later published in *Journal of Algebraic Geometry, 27*(3), 383–448 (2018), DOI 10.1090/jag/708. This finding is restricted to the arXiv v1 representation that was opened; the journal wording has not been independently checked.

**Locators opened:** Definition 2.6(i)–(ii) and Remark 2.8(i)–(ii); downloaded machine-readable single TeX source, lines 1815–1895, especially 1840–1841 and 1867–1872. The PDF text at the same numbered remark was cross-checked. The source contains the literal term “A-large” at this assertion, without a macro hiding a complement or a negation.

**Claim tested, in paraphrase:** a prime set that is A-large has natural density different from one.

**Counterexample and proof:** take Σ to be the set of all primes and A any positive-dimensional abelian variety over a finite field k. Its complement is empty. The complementary Tate representation is therefore the trivial representation of the nontrivial group G_k into the automorphism group of the zero module. It is not injective. By Definition 2.6(ii), Σ is A-large. Yet the set of all primes has natural density one in the prime numbers. This contradicts the literal assertion. The contradiction uses only the source's definitions and the elementary density of the whole set.

**Effect on this paper:** none of the proofs uses Remark 2.8(i). The citation is to Remark 2.8(ii), the construction of A-large sets with arbitrarily small natural density, whose proof was read and is unaffected by this counterexample. No correction to a theorem depending on (i) is asserted here. No proposed replacement for the remark is credited to the authors without checking the cited predecessor.

**Retrieval, 3 December 2026:** https://arxiv.org/src/1708.08773, gzip single-source SHA-256 `a6ad29f4cf819b42728f6d7d5cd175ac339b9039e48108ea652ba3afba7ab496`; https://arxiv.org/pdf/1708.08773, PDF SHA-256 `1ccb2d23cdf095d1e63d6f6fc7fb178c57e9be551fd822ba1a238eeeb1d7bcfa`. The files are read-only scratch sources and are not included in the deliverable.

**Checks:** found by GPT-6 Astra (OpenAI), ChatGPT Pro mode, characteristic-p review, 3 December 2026. Independently checked by a separate instance of GPT-6 Astra (OpenAI), ChatGPT Pro mode, which reopened Definition 2.6 and Remark 2.8(i), checked the macro/complement issue and verified the all-primes counterexample. This is a source-guided targeted refutation of one sentence, not a refutation of Proposition 2.12 or the paper as a whole.
