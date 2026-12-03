Model: GPT-6 Astra Pro (OpenAI). Separate mode and effort setting: not exposed by the runtime.

# Computation audit — E_IA_00_GT2

Reviewer/author: `/root/p08_computations`. Date: 2 December 2026.

This audit covers every numerical computation asserted in the provenance
paragraph of the submitted Claude-origin paper. Its mathematical target is
the equations actually printed in this paper, including cabling. No later
paper is reviewed here, and the finished paper-7 review is unchanged.

## Provenance and scope

The public workbench tree and the supplied files do not identify the historical
series programs, grt program, input fixtures or original output. The bounded
search, exact commit and hashes are recorded in `HISTORICAL_PROVENANCE.md`.
Decision D009 applies: the current programs are newly written, fully specified
reproductions. They do not certify the occurrence or exact inputs of the old
reported runs.

All three programs are standalone. The Lie evaluator adapts the review's previously
checked paper-7 Lyndon/semidirect algorithm, adding the cabling equation and
explicit kernel and lattice witnesses. It has no runtime dependency on the
paper-7 files. The series program is newly implemented with exact dictionaries
of noncommutative words. All integer and rational arithmetic is exact; no
numerical tolerance or floating-point rank is used.

## The truncated-series assertions

`check_gt2_series.py` uses the Magnus variables `S=x-1`, `T=y-1` and ordinary
commutator convention `aba^{-1}b^{-1}`. Its pair law is the paper's
`a star b = a Phi_a(b)`, where `Phi_a(S)=S` and
`Phi_a(T)=a^{-1}(1+T)a-1`. Formal division solves
`G Phi_G(a)=R` by a contracting substitution; each answer is substituted back,
and the inverse is checked on both sides. An associativity fixture and an
actual commutator fix the order/sign convention independently of the expected
Ihara formula.

The symbolic degree-two hexagon calculation retains an indeterminate `m` and
the indeterminate commutator coefficient `a`. It obtains
`1 + (3a-m(m+1)/2)[S,T]`, so `a=m(m+1)/6=(lambda^2-1)/24` for
`lambda=2m+1`. In degree three it starts from the general Lie logarithm
`a[X,Y]+alpha[X,[X,Y]]+beta[Y,[X,Y]]`, with `X=log(1+S)` and `Y=log(1+T)`.
It checks the coefficient identities `SST: alpha-a/2` and
`STT: -beta-a/2`. The solved conjugation equation gives precisely
`-2alpha[S,[S,T]]-2beta[T,[S,T]]` in degree three. Writing
`a=2k+1`, `alpha=u+a/2`, `beta=v-a/2` proves the required parity coefficient
by coefficient as a polynomial identity.

The finite degree-seven low fixtures are all 27 free-group words
`[x,y]^a [x,[x,y]]^u [y,[x,y]]^v`, with
`a in {-1,1,3}` and `u,v in {-1,0,1}`. Their exact commutators with inversion
are computed through degree seven, have no terms in degrees one and two, and
have degree-three reduction `s3`. Every resulting series is included in the
output. These fixtures are actual integral free-group words, but are not
asserted to satisfy the full GT equations.

For leading brackets the program tests every pair of associative monomials
of degrees `(3,3)`, `(3,4)` and `(4,3)`: 320 pairs in total. Through degree
`d+n`, the difference between the two products is exactly the Ihara bracket.
This checks the whole bilinear identity in those degrees, not merely selected
Lie elements.

The jet calculation uses every monomial of degrees `n,n+1,n+2`, for each
`n=3,4,5`, and each of the specified pairs
`(t,a2)=(5,1),(13,3),(-3,-1)`: 1,176 tests. The degree-two part of `a` is
`a2[S,T]`; explicitly stated higher terms vary as well. It computes the actual
formal conjugation and the actual star power `u^{-t^n}`, rather than replacing
the latter by the claimed linear approximation. In every test the degree-n
term vanishes exactly and the full reduction through degree `n+2` is
`1+{[S,T],q}`. Separately, the symbolic expressions for `binomial(5+8k,2)`
and `binomial(5+8k,3)` have even 2-adic coefficients. The degree argument
explaining why these finite computations reflect the general lemma belongs to
the mathematical proof review; a finite run is not labelled a proof of the
unbounded theorem.

Initial execution: PASS, 5.27 seconds. The separate mathematical reviewer has
fully read the program and rerun it successfully; its receipt pins the final
source and independently produced output.

The supplementary `check_depth_coordinates.py` checks the correction to the
last remark: the Soulé characters belong to the exponential coordinates b_k,
not the raw Magnus coefficients B_k. It independently compares composition by
`e^s-1` with `k! S(n,k)/n!` through degree seven, obtaining in particular
`b3=B3+B2` and `b4=B4+3B3/2+7B2/12`. Root has fully read and rerun the script,
with byte-identical output; `root_checks/DEPTH_COORDINATES_CHECK.json` records
the separate check before insertion.

## Integral free-Lie equations

Weight one is zero directly over every coefficient field: for
`psi(S,T)=aS+bT`, the printed pentagon's left side minus right side is
`-a t12-b t34`. The degree-one generators of t4 are independent, because
its defining relations have degree two. Thus a=b=0. This also supplies the
trivial weight-one case of the reported range through weight nine; the
program starts with the nontrivial equation construction at weight two.
Willwacher, v4, Example 1.2, p.2 gives the corresponding characteristic-two
check explicitly. The separate mathematical reviewer checked the displayed
degree-one coefficient identity and its conclusion over every field.

In each weight `n`, the ordered Lyndon words give the standard integral basis
of `Lie_Z(S,T)_n`. Standard bracketing uses the longest proper Lyndon suffix.
Its associative leading coefficient is one, so triangular elimination gives
integral coordinates and certifies membership in the free Lie ring.

The program imposes the paper's antisymmetry, three-cycle and cabling equations
literally. The pentagon is evaluated in
`t4 = t3 semidirect Lie(x=t14,y=t24,z=t34)`.
On the free ideal, `t12` acts by
`x->[x,y], y->-[x,y], z->0`, and `t23` acts by
`x->0, y->[y,z], z->-[y,z]`. The evaluator extends these derivations by
Leibniz's rule and takes their commutator for each Lie bracket. If `mixed(psi)`
is the free-ideal component of `psi(t12,t23+t24)`, the pentagon free component,
up to an irrelevant common minus sign, is

```
psi(-y-z,z) + psi(-x-y-z,y+z) - psi(-x-y-z,z) - mixed(psi).
```

The remaining `t3` components cancel. This is an exact integral realization of
the printed five-term equation, not a replacement by a quotient chosen for the
desired answer. The separate reviewer has rederived this identification.

All pentagon rows are retained in weights through nine. For weights ten through
twelve, deterministic selected pentagon coefficient equations are retained
together with all three two-letter equation families. Selection is only a way
to shorten an exact rank certificate. The entire pentagon tensor is computed
for every basis column and accumulated against every claimed kernel witness.
Thus every claimed witness is tested against every equation, including all
omitted rows.

If the retained matrix has rank `r` modulo 1,000,003, its rank over the rationals
is at least `r`, and the full equation system has kernel of dimension at most
`number_of_columns-r`. Matching independent exact full-kernel witnesses prove
equality. In characteristic two the same argument takes place entirely over
the finite field. No inference from a sampled row is probabilistic: an
insufficient selected matrix causes an assertion failure. The saved matrices
contain exact integer coefficients and row labels.

### Primitive odd generators

In weights 3,5,7,9 the exact rational nullspace is one-dimensional. Dividing an
integer null vector by the gcd of all its Lyndon coordinates gives a primitive
generator of the saturated integral kernel. The orientations are chosen to
match the supplied convention in the provenance paragraph; the negative sign
in weight seven is a choice of generator, not an invariant sign.

| Weight | Dimension | Coefficient of S^(n-1)T | 2-adic valuation |
|---|---:|---:|---:|
| 3 | 1 | 1 | 0 |
| 5 | 1 | 2 | 1 |
| 7 | 1 | -16 | 4 |
| 9 | 1 | 144 | 4 |

The complete integral Lyndon coordinates and associative tensor coefficients
are retained. The valuations agree with `2r-2-v2(r)` for `n=2r+1`.

### Characteristic-two theorem through weight eleven

The witnesses are calculated from `s3=[S+T,[S,T]]` and the printed recursion
`s_(n+2)={[S,T],s_n}`. In even weights eight and ten the witnesses are
`{s3,s5}` and `{s3,s7}`. In weight eleven they are
`s11` and `{s3,{s3,s5}}`. Each satisfies all four equations. Their ranks equal
the full-kernel dimensions certified by the retained equation matrix:

| Weight | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kernel dimension | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 2 |
| Recursive/bracket span rank | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 2 |

This is a finite reproduction of the reported theorem check. The unbounded
freeness theorem remains the cited theorem, checked at its source by the
source reviewer.

### Bracket lattices

The weight-eight matrix has the single column `{g3,g5}`, the weight-ten matrix
has `{g3,g7}`, and the weight-twelve matrix has the two columns
`{g3,g9}`, `{g5,g7}`, in the full integral Lyndon basis. Once these columns
are established as a rational basis of the full GT kernel, their integral
saturation is precisely `grt_1(Q)_n intersect Lie_Z(S,T)_n`. The product of
their nonzero Smith invariant factors therefore gives the requested index.
For weight twelve the gcd of all two-by-two minors is also computed.

The complete author run passed. The Smith invariant factors are `[1]`, `[1]`
and `[1,691]` in weights eight, ten and twelve, respectively. The index is
therefore `1,1,691`. In weight twelve the gcd of all 55,945 two-by-two minors
is independently 691; the coordinate matrix has rank one modulo 691. All
these indices are odd, as required by the theorem over Z2.

The weight-twelve ambient Lyndon dimension is 335. The retained equation
matrix has 18,190 rows, including 2,000 pentagon rows, and rank 333 modulo
1,000,003. Both bracket columns are independent over Q and satisfy every
coefficient of the entire pentagon and all three other equation families.
The full rational kernel consequently has dimension exactly two. Its raw
matrix-and-witness payload has SHA-256
`c2399bb3f907ce6ef248a75b5c65262bcb61a94eec8b2bd9a1f73488c08a68e1`.

`AUTHOR_EXECUTION_RECEIPT.json` records the three successful author executions,
runtime, final source/output hashes, and every matrix payload hash. The full
Lie run took 1,270.94 seconds, of which 1,135.55 seconds were in weight twelve.
The separate reviewer fully read the final script, rederived its equation
evaluator and certificate logic, and completed the entire replay in 1,260.12
seconds with exit code zero. Every output field other than elapsed seconds
agrees, and all eleven uncompressed matrix-and-witness payloads are identical.
`math/LIE_CHECK_RECEIPT.json` records this PASS, including the full weight-twelve
certificate. The final numerical replay gate is closed.

All reported computations retained in the revised manuscript have therefore
been reproduced by the new identified implementations, with a full code read
and separate execution for each program. The exact source and output hashes,
limits of the historical provenance claim, and distinction between a replay
and an independent implementation remain explicit. No numerical claim is
left pending in this computation review.
