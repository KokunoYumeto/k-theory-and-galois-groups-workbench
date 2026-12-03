Model: GPT-6 Astra Pro (OpenAI). Separate mode and effort setting: not exposed by the runtime.

# Separate targeted check of leading terms, the jet, and depth one

Reviewer: `/root/p08_computations`, 2 December 2026. This is a targeted proof
check after reading the submitted proof, not a pre-exposure independent re-proof.
It is separate from the root review and from `/root/p08_math`'s structural and
source-repair checks.

## Lemma `lem:leading`

The Magnus embedding over F2 is faithful for the stated reason: a nontrivial
element survives in a finite 2-group, whose augmentation ideal over F2 is
nilpotent, so evaluation of a finite truncation detects it. Consequently a
nonidentity series has a least nonzero homogeneous term.

For the group-like Magnus coproduct the extra term `S tensor S` has total
degree two, and likewise for T. The lowest nonzero homogeneous term is
therefore primitive for the ordinary primitive-letter coproduct. In
characteristic zero it is a free Lie polynomial; the integral Lyndon embedding
is unitriangular, so the integral tensor coefficients place it in the integral
free Lie lattice. This argument correctly uses characteristic zero before
asserting integral membership. It does not confuse primitive elements of the
tensor Hopf algebra in characteristic two with the ordinary free Lie algebra.

Antisymmetry and the three-cycle linearize in the asserted manner. In degree
two a possible `a[S,T]` gives `3a=0`, hence vanishes over Z2. The passage from
the group pentagon to the torsion-free infinitesimal pentagon requires the
completed group-algebra/PBW facts identified in root's proposed source repair;
the separate structural reviewer is checking that repair. Once this passage
is supplied, quotienting t4 by its central degree-one line cannot kill a
nonzero homogeneous Lie element of degree at least two. Thus the use of the
spherical five-point group has the stated effect in the relevant degrees.

For part (ii), `Phi_a(T)-T` begins with `[T,A]`, of degree d+1. Thus the
operator raises degree by d. Comparing `a Phi_a(b)` with `b Phi_b(a)` gives
exactly `AB-BA+D_A(B)-D_B(A)` in degree d+n, with equality below that degree.
Taking their quotient leaves this first difference unchanged. The convention
is consistent with `[D_A,D_B]=D_{ {A,B} }`, as follows by the Jacobi identity.
The exhaustive degree-six/seven bilinear checks agree with this calculation.

For part (iii), the intersection of a rational subspace with the finite free
Z2 Lie lattice is saturated. Hence reduction of L/2L is injective. The
integral defining equations reduce modulo two, including cabling, which holds
over characteristic zero and has integral coefficients. If the specified
reductions are a basis of the full F2 solution space, they are a basis of
L/2L. Nakayama and independence modulo two then give the claimed integral
basis. No rank-equality assumption is hidden in this step.

## Lemma `lem:low`

In the group hexagon, the three f factors contribute `3a[S,T]`; the pure
power product contributes `-m(m+1)[S,T]/2`. The symbolic program verifies
these coefficients directly in the Magnus coordinates. It follows that
`a=m(m+1)/6=(lambda^2-1)/24`. For `lambda=5+8k`,
`a=(3+10k+8k^2)/3` is a unit in Z2.

The equation `G Phi_G(f)=f(x^-1,y^-1)` has the correct group-law order for
`[c,h]`. Its degree-two terms cancel. In logarithmic coordinates the degree
three is `-2alpha[S,[S,T]]-2beta[T,[S,T]]`. Since `[c,h]` has multiplier one,
its leading term satisfies antisymmetry; in weight three that forces the two
coefficients to agree. The raw Magnus coefficient of SST in f is
`alpha-a/2`, so integrality forces `2alpha` to be odd when a is odd.
Consequently the leading term is a unit multiple of s3. This step does not
require division by two in Z2; the temporary alpha belongs to Q2 and only the
stated integral combinations are used. The finite parity and symbolic checks
both match the proof.

## Lemma `lem:jet`

The factorization `h=(1,f_h)(t,1)` agrees with the printed multiplication law.
For `t=5+8k`, the binomial coefficients at degrees two and three are even,
and the linear coefficient is odd. Therefore substitution by `x^t,y^t`
changes no coefficient modulo two through degree n+2 in a series starting at
degree n. The possible change of a substituted letter has degree at least
four, so the first changed total degree is n+3.

Conjugation by `(1,f_h)`, whose leading degree-two part is `[S,T]` modulo
two, changes the degree-n input first in degree n+2 by the Ihara bracket.
Terms of f_h of degree at least three begin affecting the result at n+3.
For `u^r`, all nonlinear terms begin in degree 2n; since n>=3, this is at
least n+3. With `r=-t^n`, the added factor cancels the degree-n term exactly
and cancels the original series modulo two through degree n+2. Hence the
stated congruence and the divisibility of the degree-(n+1) term follow.
The 1,176 complete-basis finite tests calculate conjugation and star powers
directly and agree. No defect in the lemma or its constants was found.

## Lemma `lem:depth`

For f in the commutator subgroup, f(S,0)=1, so every term of f-1 contains T.
The difference `Phi_f(T)-T` contains at least two T's. Consequently the terms
linear in T are additive under the pair law, including every coefficient
with T in an arbitrary position. Extracting the word S^k T therefore gives
the asserted homomorphism B. The same argument applies to conjugation by
`(1,f_h)`, even when h has multiplier other than one, because f_h still lies
in the commutator subgroup. Conjugation by `(t,1)` substitutes
`S -> (1+S)^t-1` and replaces the one occurrence of T by tT. This yields
exactly `B_(hgh^-1)(S)=t B_g((1+S)^t-1)`.

Passing to `S=e^s-1` diagonalizes this action:
`b_(hgh^-1),k=t^(k+1)b_g,k`. Proper commutators vanish under B. Therefore
the recursive correction factors in the construction of z_(n+2) disappear,
and the recursion for b has factor `t^(k+1)-t^n`, with the printed sign.

## Theorem C and exact valuations

The leading-term basis supplied by Proposition `prop:gen` realizes every
integral vector in each L_n by products of 2-adic powers of the corresponding
group commutators. Thus every nonzero vector is an actual leading term.
Any Lie relation in the leading generators involves finitely many
coefficients in each weight; dividing by their largest common power of two
would give a nonzero relation among the free mod-two generators. This proves
freeness over Z2 without an unproved rational lifting step.

Let `M_(2r)=(2r)! b_(z3),2r`. The Amice transform of the bounded integral
series is a Z2-valued measure. For every r>=1 the function `u^(2r)` is one
modulo four on units and zero modulo four on even u. Its integral is
therefore independent of r modulo four. Since B0=B1=0 and B2 is odd,
`M_2=2b2=2B2` is two modulo four. Hence each `M_(2r)` has valuation one.
The text's stronger statement that the odd-unit integrand is one modulo
eight is also correct; reduction modulo four is all that is used.

The product of recursion factors at k=2r is
`product_(j=1)^(r-1) (t^(2r+1)-t^(2j+1))`.
The unit powers do not affect valuations, and, since t=5 modulo eight,
`v2(t^(2i)-1)=3+v2(i)`. Therefore

```
v2(d_(2r+1)(z_(2r+1)))
 = 1-v2((2r)!)+3(r-1)+v2((r-1)!)
 = 1-r-v2(r!)+3(r-1)+v2((r-1)!)
 = 2r-2-v2(r).
```

No moment is allowed to vanish: valuation one of its factorial multiple
excludes this explicitly. Since the leading terms of all proper brackets
have at least two T's, d_m vanishes on them. The leading-term basis thus
gives exactly the ideal stated by Theorem C, not merely a lower or upper
bound. The finite primitive coefficients 1,2,-16,144 have valuations
0,1,4,4, as required.

For the factorial formulation in the last remarks, putting m=2r+1 gives

```
v2((m-1)!)+2r-2-v2(r)
 = 3r-2+v2((r-1)!)
 = v2(2(2m-6)!).
```

Thus the ideal `2(2m-6)! Z2` is arithmetically consistent, including m=3,
where the right side is `2*0! Z2`. This check concerns the arithmetic factor;
the normalization against the primary Ihara/Soule source is being checked
separately by the other reviewer.

## Required coordinate correction in the final remark

The final remark's `B_(sigma),k` must be `b_(sigma),k` for its identification
with cyclotomic-weight Soulé characters. The diagonal coefficients are
defined by `B_sigma(e^s-1)=sum b_(sigma),k s^k`; the raw Magnus coefficients
mix lower weights under this substitution. Since B0=B1=0, direct expansion
gives

```
b2 = B2,
b3 = B3+B2,
b4 = B4+(3/2)B3+(7/12)B2.
```

Equivalently, `b_n=sum_(k=2)^n k! S(n,k) B_k/n!`, with the Stirling numbers
of the second kind. The standalone `check_depth_coordinates.py` checks the
power-series expansion through degree seven against this independent
coefficient formula and the two displayed identities. Its initial run is
PASS, with output SHA-256
`72e6327b27b85617651dd31430d18364e71cf9c7efa81ca7e265a24adaf49f1f`.
Root has fully read the short script, derived the coefficient formula, and
rerun it separately. The result agrees byte for byte with the author output;
`root_checks/DEPTH_COORDINATES_CHECK.json` records that PASS.

The minimal manuscript repair is to replace that one `B` by `b`, retaining
the existing preceding definition of the exponential coordinates. No other
defect in these leading/low/jet/depth arguments or their exact constants was
found in this targeted check, subject to the explicitly separated source
repair for the lower-central-series passage.
