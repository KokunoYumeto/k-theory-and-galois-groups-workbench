# Theta: independent statement-first reconstruction

3 December 2026. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `review_s6_45_aut`.

## Exposure boundary and verdict at freezing

Only the five theorem environments `thm-theta-density`, `thm-theta-field`, `thm-theta-pencil`, `thm-theta-quintic`, and `thm-theta-rankone-small` were mechanically extracted from the current main source. The root supplied definitions of the Raynaud bundle, the strata, the torsion subgroup, primitive factor, and the rank-one curve. No manuscript proof, proof overview, auxiliary lemma, computation program, or computation output was opened before the derivations below. The source hash at statement extraction was `fe263f78b0f2c18a309afd8c1cae8145d6884b9eb6346b85763f370b021a63f6`. The parent had mentioned a correction concerning the scope of external generic-curve results, without supplying its mathematical proof.

The field bound, generic pencil assertion, asymptotic pencil bound, quintic parametrization and its geometric finite-field examples, and rank-one small-degree assertions have complete reconstructions below. The generic torsion exclusion in both positive-rank strata also has a deformation reconstruction. The density proof is complete **conditional on the precise open geometric odd-adic monodromy input stated below**, whose external applicability remains to be verified after freezing. The special numerical lower bound for exponent nineteen in the pencil has not been reconstructed. These two limits must not be hidden by calling the whole five-theorem package a blind reproof.

The finite algebra program in `theta_statement_first/quintic_elimination.py` was written from the norm calculation in this note, without manuscript code or inputs. Two isolated runs agree. Its JSON output and run receipts are in the same directory.

## 1. Common geometric dictionary

Let the characteristic be two, let C have genus two, let F:C→X=C^(1) be relative Frobenius, and let B be the cokernel of O_X→F_*O_C. It is a line bundle of degree one with B²=ω_X. Thus its theta support is the image of X under P↦O(P)⊗B⁻¹: a smooth irreducible genus-two divisor on J=Pic⁰(X). Its self-intersection is two. A nonzero translation cannot preserve it, because its line bundle defines a principal polarization.

For an Artin–Schreier model y²+y=r(x), the exact differential dx identifies B with half of its divisor. In the models below this gives an explicit degree-one divisor class. In particular the symmetry B²=ω makes theta invariant under inversion. If B is the class of a Weierstrass point W, theta contains zero and is the Abel–Jacobi curve based at W.

The cover dictionary can be recovered directly from the defining Frobenius sequence. For a nontrivial prime-to-two torsion line bundle L, both H⁰(L) and H⁰(F*L) vanish. The kernel of the Frobenius map on the corresponding one-dimensional H¹ space is therefore H⁰(B⊗L). A cyclic étale cover of odd degree n decomposes its nontrivial character cohomology into these one-dimensional spaces; Frobenius permutes them by multiplication by two on the character index. On each orbit, stable rank is the orbit length if every map is nonzero, and zero if at least one map is zero. Consequently its Prym is ordinary precisely when theta avoids every nonzero power of the defining torsion class. Its primitive factor has rank zero precisely when every doubling orbit of faithful characters meets theta. For n=3 and n=5 doubling is transitive on the nonzero characters, so primitive rank is either zero or the full dimension, and the zero case is equivalent to theta containing a nonzero point in that cyclic subgroup.

This explains the cover conclusions from the torsion calculations; no generic-cover theorem is assumed in this dictionary.

## 2. Complete proof of the finite-field bound

Write σ=Frob_q^d, where d kills the action on every J[ℓ], ℓ∈S. Since ℓ is odd, σ lies in the congruence subgroup 1+ℓ End(T_ℓJ). Let P be an S-primary torsion point on theta. Suppose σP≠P, and let M be the order of its orbit. On each ℓ-primary component the orbit order is an ℓ-power, because the congruence subgroup is pro-ℓ. Hence every prime divisor of M lies in S. Choose ℓ|M and put τ=σ^(M/ℓ). Its orbit on P has length ℓ.

On every primary component of P at a prime different from ℓ, τ acts trivially: the orbit order divides both an ℓ-power and a power of that different prime. On T_ℓJ write A=τ−1, which is divisible by ℓ. The identity

    τ^ℓ−1 = ℓ V A,   V = 1 mod ℓ

holds in End(T_ℓJ). Indeed Σ_{j=0}^{ℓ−1}(1+A)^j divided by ℓ is integral and congruent to one; here oddness of ℓ is essential. The operator V is invertible and commutes with A. As τ^ℓP=P, the nonzero difference T=τP−P has order ℓ. Moreover τT=T because A is divisible by ℓ. Thus the orbit is exactly P,P+T,...,P+(ℓ−1)T.

All these points belong to theta, since theta is defined over the base field. They also belong to theta+T. These two divisors are distinct and have intersection number two, but the orbit gives at least three distinct points in their intersection. This contradiction proves σP=P. Thus P is rational over F_(q^d), including all unbounded prime powers in S. The empty-set case concerns only zero. Taking the least common multiple of the orders on J[ℓ] gives the stated d, and replacing these orders by |GL₄(F_ℓ)| gives the uniform bound.

Controls: the argument uses ℓ odd, the principal irreducible genus-two theta divisor, and the full residual action. It is not a bound for arbitrary divisors in higher dimension or for two-primary torsion.

## 3. Complete reconstruction of the supersingular pencil, except the special e=19 count

Put x=(u²+t²u+t)/(t³+1). The exclusions t∉F₄ are exactly t≠0 and t³≠1. Removing the even powers from x³ gives an Artin–Schreier polynomial whose leading odd term has degree five and nonzero coefficient t²/(t³+1)³. The curve has genus two and one branch point, hence rank zero. A rank-zero abelian surface is supersingular (the other possible Newton slopes of a surface cannot have denominator three). The unique geometric two-primary point of its Jacobian is zero. The Raynaud class is the point at infinity, since div(du)=2∞.

There are two maps to the fixed elliptic curve E:Y²+Y=X³:

    q₁(u,y) = (x,y),
    q₂(u,y) = (x+t⁻², y+u/t²+x/t+t⁻³).

For the second map direct substitution gives

    (y+u/t²+x/t+t⁻³)²+(y+u/t²+x/t+t⁻³)
      = x³+t⁻²x²+t⁻⁴x+t⁻⁶ = (x+t⁻²)³.

Both maps have degree two and send infinity to infinity. The involution u↦u+t² fixes q₁ and sends q₂ to its negative. Therefore the cross push–pull maps vanish: they equal their own negatives, and Hom groups of abelian varieties are torsion-free. The self push–pull maps are [2]. The maps J→E² and E²→J are consequently isogenies with two-primary kernels; in particular they identify every odd torsion subgroup.

If a nonzero odd-torsion point of theta is represented by P≠∞, both q₁(P),q₂(P) are finite odd-torsion points of the constant E and therefore have coordinates in the algebraic closure of the finite constant field. But their x-coordinates sum to t⁻². This is impossible when t is transcendental. The generic theta has no nonzero odd torsion. The cover dictionary in Section 1 gives ordinary Prym for every connected odd cyclic étale cover.

For the finite-field bound let t∈F_(4^e)\F₄. On E, Frobenius at four is [−2], as follows from #E(F₂)=3 and its Frobenius equation. The isogeny above gives the same scalar action [(-2)^e] on odd torsion of J. Theta is stable under that scalar and under inversion, hence under multiplication by 2^e.

Suppose a cyclic étale cover of odd degree n has primitive rank zero, and let G be its cyclic torsion subgroup. For each doubling orbit O among generators of G, the cover dictionary gives a point in O∩theta. Stability under 2^e then gives at least |O|/gcd(e,|O|)≥|O|/e points in that intersection. If r is the number of generators of G lying on theta, then

    r ≥ φ(n)/e.

There is an elementary genus-two bound on A=G∩theta, which is symmetric and contains zero. If a−b=c−d is nonzero with a,b,c,d∈A, the effective degree-two divisors a+d and c+b are linearly equivalent. They are either equal as divisors, or both lie in the hyperelliptic canonical pencil. Thus for each nonzero difference there are at most two ordered pairs, exchanged by (a,b)↦(−b,−a). For the |A|−1 distinct differences 2a, a∈A\{0}, the pair (a,−a) is the sole pair. Counting ordered differences gives

    |A|(|A|−1) ≤ 2(n−1)−(|A|−1),  hence |A|²≤2n−1.

In particular φ(n)/e≤r≤|A|−1<sqrt(2n). For odd n, prime-by-prime multiplication gives φ(n)≥(2/3)n^(5/6): for every prime p≥5 one has (p−1)^6≥p^5, higher prime powers only improve the ratio, and the single possible factor at three is larger than 2/3. It follows that

    n < (27 sqrt(2)/4)e³ < 10e³.

For each n below that bound, an offending parameter has a nonzero exact-order-n point P on theta. The pair (q₁(P),q₂(P)) lies in E[n]², a set of n⁴ points, and determines t uniquely through t⁻²=x(q₁P)+x(q₂P). Neither image is infinite unless P=∞. Thus the number of bad parameters is at most the sum of n⁴ for odd 3≤n<10e³, which is strictly less than (10e³)^5. Polynomial growth divided by 4^e proves the asserted limiting proportion.

This argument does not reproduce the sharper number 274,787,348,304 at e=19. As an exploratory restriction only, the Sidon inequality and the necessity that gcd(ord_n(2),19)>1 leave the candidate degrees 191,229,361,419,457,571,573,647,687,955,1083,1257,1371 before further restrictions. This list was computed in scratch and is not a certificate for the numerical theorem. No sharper conclusion is claimed here before reading its proof.

## 4. Generic positive-rank strata and the density mechanism

The generic pencil result can supply the generic torsion exclusion without assuming a generic Prym theorem. Every genus-two rank-one curve over an algebraically closed characteristic-two field has, after coordinate and Artin–Schreier changes, the form z²+z=x³+ax+b/x with b≠0. The parameter space is irreducible and dominates the rank-one stratum. Similarly every ordinary genus-two curve has form y²+y=ax+b/x+c/(x+1), abc≠0, and the irreducible three-dimensional parameter space dominates the ordinary stratum. In particular these strata are geometrically irreducible at the level needed here; framings add an irreducible projective linear group.

A smooth one-pole genus-two curve y²+y=P(x), deg P=5, is a limit of rank-one curves via

    y²+y=P(x)/(1+s x),

or, putting z=(1+s x)y,

    z²+(1+s x)z=(1+s x)P(x).

At s=0 this is the given smooth curve. The proper hyperelliptic family remains smooth on a neighborhood of that fibre. For generic s the finite pole is simple and the infinity pole has reduced odd order three, giving rank one. The local infinity equation makes the smoothness explicit: in coordinates w=1/x, Z=z/x³ it is

    Z²+w²(w+s)Z=(w+s) P̃(w),  P̃(0)≠0.

Its derivative in w at (s,w,Z)=(0,0,0) is P̃(0), so there is no singular special point hidden at infinity. Rank-two deformations can instead use the proper equation with homogeneous cubic hyperelliptic coefficient Z³+sX³ and fixed sextic Z P_hom(X,Z); the three roots of the generic cubic are distinct, and smoothness again follows from the smooth special fibre.

For each fixed odd N, the locus where theta contains a nonzero N-torsion point is closed in a smooth family: it is the image of the intersection of theta with the finite étale N-torsion scheme with its zero section removed. Nonzero torsion cannot specialize to zero in that finite étale scheme. If this locus contained the generic point of either irreducible positive-rank stratum, it would contain the whole stratum and its specialization to the generic pencil curve. Section 3 excludes that specialization. Thus the geometric generic curve in either positive-rank stratum avoids all nonzero odd torsion. The cover dictionary supplies its Prym conclusion.

For the finite-field density assertion I independently obtain the following precise reduction. Required external input: for each odd ℓ, the geometric ℓ-adic monodromy of the universal Jacobian on the framed positive-rank genus-two stratum is open in Sp₄(Z_ℓ). Finite étale geometrically integral covers retain an open subgroup, and restriction to a dense open does not shrink that image. This input has not been source-verified in this blind attempt.

Fix S and let d=lcm_{ℓ∈S}|GL₄(F_ℓ)|. For a finite-field fibre and its Frobenius F, Section 2 places every theta point supported on S in ker(F^d−1). If such a point has an ℓ-primary part of order at least ℓ^K, then

    v_ℓ(det(F^d−1)) ≥ K.

Otherwise its order divides the fixed N_K=∏_{ℓ∈S}ℓ^K. The corresponding nonzero-N_K theta locus is proper closed by the preceding generic exclusion; for fixed K, its proportion of F_(q^m) points tends to zero.

On an open geometric monodromy group Γ_ℓ⊂Sp₄(Z_ℓ), the polynomial det(g^d−1) is nonzero on every arithmetic Frobenius coset. Indeed each such coset is Zariski dense in the fixed-similitude component; diagonal matrices with entries a,b,μ/a,μ/b show that the polynomial is not identically zero there. Its zero set therefore has Haar measure zero. The measures of the sets v_ℓ(det(g^d−1))≥K tend to zero uniformly as the arithmetic coset varies in its compact closure. One way to see the uniformity is to regard these measures as continuous locally constant functions of the coset representative: they decrease pointwise to zero, so compactness and the decreasing closed-set argument give uniform convergence.

Finite-level Chebotarev gives equidistribution in the permitted Frobenius coset for each fixed K, with an error tending to zero as m→∞. First let m→∞ with K fixed, then K→∞, and use a finite union bound over ℓ∈S. This proves density one, with unbounded exponents. The same proof applies to every indicated finite étale cover and its dense opens. It does not replace the required monodromy input by an assumption of independent distributions at different primes; no such independence is needed.

## 5. Complete quintic parametrization from a norm equation

For C:y²+y=ax+b/x+c/(x+1), let W₀,W₁,W∞ be the three ramification points. The different exponents are two, so

    div(dx)=2W₀+2W₁−2W∞,  B=W₀+W₁−W∞.

The degree-five theta condition is 5P∼5B∼D=W₀+W₁+3W∞. Riemann–Roch gives the four-dimensional space L(D) with basis 1,x,y,xy. A function with divisor 5P−D must have nonzero xy coefficient, so after scaling it has form

    h=α+βx+(x+d)y.

Its nonzero residues at W₀,W₁ force d≠0,1. Write t=x(P). The point cannot be a ramification point, since those theta classes are nonzero two-torsion rather than five-torsion. The norm condition is

    x(x+1) Nm(h)=a(x+t)^5.

Evaluation at zero and one gives

    b=a t^5/d²,   c=a(t+1)^5/(d+1)².

Comparing the remaining coefficients gives

    β²+β=a(t+1),
    α+βd=v=b+c+ad²+a(t+1),
    α²+αd=c+a(t+1).

Put

    Q=t^5/d²+(t+1)^5/(d+1)²+d²+t+1
      =(t+d)^4(t+d²)/(d²(d+1)²),

so v=aQ. Substituting α=v+βd reduces the last condition to a²Q²+aR=0, where

    R=dQ+(d²+1)(t+1)+(t+1)^5/(d+1)²
      =(t+d)^5/(d(d+1)).

The value t=d is excluded because then h is divisible by x+d and vanishes on both points above t, rather than to order five at a single point. If t=d²≠d, Q vanishes but R does not, which is impossible. The other exclusions t=0,1 follow from nonvanishing b,c. Division now gives exactly

    a=d³(d+1)³ / ((t+d)³(t+d²)²),
    b=a t^5/d²,
    c=a(t+1)^5/(d+1)².

Conversely take parameters satisfying these equations and exclusions. Solve β²+β=a(t+1), put α=aQ+βd, and form h. Its norm is a(x+t)^5/[x(x+1)]. Since t≠d, only one of the two points above x=t is a zero, and its order is five. The poles are exactly D. Hence P−B has exact order five and lies on theta. The degree-five cover dictionary proves the required primitive-rank criterion.

To obtain the supersingular quotient, lift the hyperelliptic involution to the degree-five cyclic cover Y. Since it inverts the deck group and five is odd, a lift can be chosen with order two. It has exactly one fixed point over each W_i, with different exponent two, since Y→C is étale. The curve Y has genus six. Riemann–Hurwitz for its involution quotient D gives 10=2(2g(D)−2)+6, hence g(D)=2. The Deuring–Shafarevich rank formula gives f(Y)−1=2(f(D)−1)+3. When the Prym has rank zero, f(Y)=f(C)=2, so f(D)=0. Thus D is supersingular of genus two.

### Exact finite examples and geometric exclusion

For β³+β+1=0, the choice d=β,t=β+1 in the displayed parametrization gives (a,b,c)=(β²,β,β). This was checked in the independent F₈ calculation; d and t can also be exchanged.

The cubic analogue is particularly short. Here 3B∼W₀+W₁+W∞, whose Riemann–Roch space has basis 1,y. The norm of y+α shows that a nonzero cubic theta point exists exactly when

    b=a t³,   c=a(t+1)³

for t≠0,1. For the F₈ triple b=c forces t²+t+1=0, hence t³=1, whereas b/a=β⁻¹≠1. This excludes cubic primitive rank zero over the algebraic closure, not just over F₈.

For the twenty-seven F₄ triples the independent program performs geometric polynomial elimination. Put r=d²=(a/b)t^5. The second parameter equation becomes

    F(t)=c(r+1)+a(t+1)^5=0.

Squaring the first parameter equation eliminates d:

    G(t)=a²(t²+r)^3(t²+r²)^2+r³(r+1)^3=0.

Because squaring is bijective over an algebraic closure in characteristic two, this loses no geometric solution. The forbidden locus is cut out by

    t(t+1)r(r+1)(t²+r)(t²+r²).

For each of the twenty-seven triples, compute gcd(F,G) over F₄ and repeatedly divide out its gcd with this forbidden polynomial. Every saturated gcd is one. Therefore there are no geometric solutions, including ones over arbitrary finite extensions. The F₈ triple is a positive control: its saturated gcd is a nonconstant quadratic and the explicit witnesses above survive. The full twenty-seven-row record, polynomial coefficients, field conventions, and two clean-run hashes are saved. This is a separate elimination program derived from this proof, not a replay of manuscript code.

## 6. Complete rank-one small-degree reconstruction

For C:z²+z=x³+ax+b/x with b≠0, the different exponents at infinity and zero are four and two. Thus div(dx)=2W₀ and B=W₀. A cubic theta point would require a function with divisor 3P−3W₀. The Weierstrass semigroup at W₀ has gaps one and three; explicitly L(3W₀) has basis 1,1/x. There is no function with a pole of order three. Hence theta has no nonzero three-torsion and every cyclic cubic primitive factor is ordinary.

For five-torsion, L(5W₀) has basis 1,1/x,1/x²,z/x². A function with divisor 5P−5W₀ can be scaled to

    h=(z+c₀+c₁x+c₂x²)/x².

Let t=x(P). Multiplying its norm by x^5 gives

    c₂²x^5+x^4+(c₁²+c₂)x³+(a+c₁)x²+(c₀²+c₀)x+b
      = c₂²(x+t)^5.

Coefficient comparison forces

    c₁=a,  c₂=a²,  t=a⁻⁴,
    b=a⁻¹⁶,  c₀²+c₀=a⁻¹².

Thus a must be nonzero and the condition is exactly ba^16=1. Conversely these equations give a norm with its sole zero over t, and the nonzero z coefficient ensures that only one of the two points over t is a zero. The two choices of c₀ give the two points P and its hyperelliptic conjugate, hence exactly the two nonzero theta points L and −L of order five. They generate one cyclic subgroup. There are (5⁴−1)/4=156 cyclic order-five subgroups of J[5]. Doubling is transitive on the four nonzero points of each; therefore exactly this one cover has primitive rank zero, and every other primitive factor is ordinary. If ba^16≠1 there is no such subgroup and all 156 factors are ordinary.

Controls: a=0 automatically falls in the no-quintic case because b≠0. The cubic argument depends on the gap at the distinguished Raynaud point; substituting the other ramification point without computing B would not be justified. Counting theta points rather than merely rational points is essential.

## Checks still needed after the freeze

1. Verify the exact external monodromy statement and its hypotheses on these strata and their framed finite covers; then compare the manuscript density proof.
2. Read and independently verify the sharper finite bound at e=19. The polynomial asymptotic bound alone does not imply that numerical assertion.
3. Compare all five original proofs with the independent derivations above, preserving this exposure history.
4. Separately targeted-check the root's newly frozen Fermat localization argument, as requested, after this freeze.
