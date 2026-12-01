#!/usr/bin/env python3
"""Assemble a self-contained paper from checked source proof bodies and new text.
Source files are inputs only. This assembly is source-guided, not a blind proof.
"""
from pathlib import Path
import hashlib, json, re
ROOT=Path(__file__).resolve().parents[2]
WORK=ROOT/"VOL_I_B_SECTIONS_work"
OUT=WORK/"papers/04_charp"
OUT.mkdir(parents=True,exist_ok=True)
STEM="VOL_I_B_SECTIONS_04_charp"
SRC={
 "base":ROOT/"VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex",
 "successor":ROOT/"VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex"}
TEXT={k:p.read_text() for k,p in SRC.items()}
SPANS=[]
LABELS={
 "A.1":"thm-charp-finite","A.2":"lem-charp-free","A.3":"prop-charp-relative",
 "A.4":"prop-charp-arithmetic","A.5":"prop-charp-boundary",
 "A.14":"lem-charp-open","A.15":"prop-charp-compactification",
 "A.17":"lem-charp-normalizer","A.18":"prop-charp-recognition",
 "A.19":"prop-charp-criterion","A.20":"prop-charp-field-criterion",
 "A.21":"lem-charp-support","A.30":"lem-charp-kummer",
 "A.31":"prop-charp-covering","A.32":"prop-charp-specialization",
 "A.33":"thm-charp-fg","A.42":"prop-charp-orientation",
 "A.43":"lem-charp-evaluation","A.49":"prop-charp-recognition"}
def extract(key,number):
 t=TEXT[key]; a=t.index(r"\begin{claim}{"+number+"}")
 s=t.index("\n",a)+1;e=t.index(r"\end{claim}",s)
 b=t.index(r"\begin{proof}",e);z=t.index(r"\end{proof}",b)+len(r"\end{proof}")
 SPANS.append(dict(source=str(SRC[key].relative_to(ROOT)),statement=number,
  first_line=t[:a].count("\n")+1,last_line=t[:z].count("\n")+1,
  source_sha256=hashlib.sha256(SRC[key].read_bytes()).hexdigest(),
  proof_body_sha256=hashlib.sha256(t[b:z].encode()).hexdigest()))
 return t[s:e].strip(),t[b:z]
def clean(t):
 t=re.sub(r"\\statementref\{([^}]+)\}",lambda m:r"\ref{"+LABELS[m.group(1)]+"}",t)
 for a,b in sorted(LABELS.items(),key=lambda x:-len(x[0])):
  t=re.sub(r"(?<![A-Za-z0-9.])"+re.escape(a)+r"(?![0-9.])",lambda m:r"\ref{"+b+"}",t)
 for a,b in (("LA_SGA1","SGA1"),("LA_ST2009","SaidiTamagawa2009"),
             ("MilneEtale","Milne2013"),("WeilCurves","Deligne1974")):t=t.replace(a,b)
 t=t.replace(r"\'etale","@@ETALE@@").replace(r"\'Etale","@@CAPETALE@@")
 t=t.replace("etale",r"\'etale").replace("Etale",r"\'Etale")
 t=t.replace("@@ETALE@@",r"\'etale").replace("@@CAPETALE@@",r"\'Etale")
 return t
def block(key,number,env,title,edit=None):
 s,p=extract(key,number)
 if edit:s,p=edit(s,p)
 return r"\begin{"+env+"}["+title+r"]\label{"+LABELS[number]+"}\n"+clean(s)+"\n"+r"\end{"+env+"}\n"+clean(p)+"\n"
parts=[]
def add(t):parts.append(t.strip()+"\n")

add(r"""
\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,microtype}
\usepackage[margin=27mm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage[authoryear,round]{natbib}
\usepackage{enumitem,booktabs,longtable,xcolor}
\usepackage[colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black]{hyperref}
\usepackage{url}
\emergencystretch=1.5em
\setlength{\parskip}{3pt}
\setlength{\parindent}{1.2em}
\newcommand{\Q}{\mathbb Q}
\newcommand{\Z}{\mathbb Z}
\newcommand{\F}{\mathbb F}
\newcommand{\Gal}{\operatorname{Gal}}
\newcommand{\Hom}{\operatorname{Hom}}
\newcommand{\Aut}{\operatorname{Aut}}
\newcommand{\Inn}{\operatorname{Inn}}
\newcommand{\Spec}{\operatorname{Spec}}
\newcommand{\Pic}{\operatorname{Pic}}
\newcommand{\pr}{\operatorname{pr}}
\newcommand{\im}{\operatorname{im}}
\newcommand{\crr}{\mathrm{c}r}
\newcommand{\workbenchurl}{https://github.com/KokunoYumeto/k-theory-and-galois-groups-workbench}
\newcommand{\recordurl}{https://github.com/KokunoYumeto/mathematics-workbenches}
\newtheorem{maintheorem}{Theorem}
\renewcommand{\themaintheorem}{\Alph{maintheorem}}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{example}[theorem]{Example}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\title{Prime-to-characteristic point separation,\\after Grothendieck}
\author{}
\date{30 November 2026}
\begin{document}
\maketitle
\begin{abstract}
Grothendieck asked whether a divisor difference that remains
characteristic-primary torsion on every pointed prime-to-characteristic
cover must come from equal points. We prove that rational points of a
proper hyperbolic curve over a finite field give distinct section classes
of its arithmetic fundamental group with maximal geometric
prime-to-characteristic quotient. The arithmetic Galois group is kept
whole. The result holds after every finite extension of constants and
implies point injectivity for every hyperbolic curve over a field
finitely generated in positive characteristic. We prove the relative
configuration exactness, transport of cusp groups, and recovery of
point sections needed for this implication. A support field for
characteristic-primary Jacobian differences and a Kummer cover then
reduce separation to the Weil bound. We also identify Grothendieck's
covering condition with section collision and give the
characteristic-zero consequence for the full fundamental group.
The mathematics and text were produced and source-checked by GPT-6
Astra (OpenAI), ChatGPT Pro mode, with separate same-model checks;
the effort setting is not exposed, and no human has checked this paper.
\end{abstract}

\section{Grothendieck's question and the results}
\label{sec-charp-results}
This paper, in the series \emph{The Galois theory of the tower, II:
sections and points}, concerns the injectivity of the map from rational
points to sections of an arithmetic fundamental group. Grothendieck
observed that prime-to-characteristic Kummer theory can see a difference
of points only modulo characteristic-primary torsion, and asked whether
requiring the same condition on pointed covers forces the two points
to coincide \citep[cote~149, scans~35--36]{Grothendieck}. His covering
idea supplies the question addressed here. The configuration-space
and cuspidal arguments below prove the separation assertion and its
extensions to finitely generated fields.

\subsection{Groups, sections, and the two main theorems}
Let $K$ be a field of characteristic $p>0$, let $\bar K$ be an
algebraic closure, and write $G_K=\Gal(K^{\mathrm{sep}}/K)$.
For a smooth geometrically connected curve $X/K$, with a fixed
geometric base point, define
\[
 \Delta_X=\pi_1(X_{\bar K})^{(p')},\qquad
 \Pi_X=\pi_1(X)/\ker\bigl(\pi_1(X_{\bar K})\longrightarrow\Delta_X\bigr).
\]
Here $(p')$ denotes the inverse limit of all finite quotients of order
prime to $p$. Thus
\[
 1\longrightarrow\Delta_X\longrightarrow\Pi_X
    \xrightarrow{\pr}G_K\longrightarrow1.
\]
All group maps are continuous. A section is a homomorphism
$s:G_K\to\Pi_X$ with $\pr\circ s=\operatorname{id}$; its class is
taken under conjugation by $\Delta_X$. A rational point determines
such a class through its decomposition subgroup. Denote the resulting
map by
\[
             \operatorname{sec}_X:X(K)\longrightarrow
                    \operatorname{Sect}(\Pi_X/G_K)/\Delta_X .
\]
The operation $(p')$ is applied only to the geometric group; no
prime-to-$p$ quotient of $G_K$ is taken.

\begin{maintheorem}[Proper curves over finite fields]\label{thm-charp-finite}
Let $k$ be a finite field of characteristic $p$, and let $C/k$ be a
smooth proper geometrically connected curve of genus at least two.
Then $\operatorname{sec}_{C_L}$ is injective for every finite extension
$L/k$.
\end{maintheorem}
The theorem says that two distinct points remain distinguishable by
their full geometric prime-to-$p$ section classes. The assertion holds
over each finite extension separately, with its whole absolute Galois
group. It resolves Grothendieck's pointed-cover question in the
proper hyperbolic finite-field case: the precise equivalence with his
covering condition is Proposition~\ref{prop-charp-covering}.

A smooth geometrically connected curve is \emph{hyperbolic} if, over
an algebraic closure, its smooth proper compactification has genus
$g$ and its complement consists of $d$ points with $2g-2+d>0$.
\begin{maintheorem}[Hyperbolic curves over finitely generated fields]
\label{thm-charp-fg}
Let $K$ be a field finitely generated over $\F_p$, and let $X/K$ be a
smooth geometrically connected hyperbolic curve. Then
$\operatorname{sec}_X$ is injective. The same conclusion holds after
every finite extension of $K$.
\end{maintheorem}
Theorem~\ref{thm-charp-fg} includes affine curves whose compactification
has genus zero or one. Their proofs use Kummer theory and, in genus
one, a generalized Jacobian with reduced boundary. The proper
genus-at-least-two case follows by specialization from
Theorem~\ref{thm-charp-finite}. Conversely, finite fields and their
proper hyperbolic curves are included in
Theorem~\ref{thm-charp-fg}, so these positive-characteristic assertions
are equivalent. Corollary~\ref{cor-charp-characteristic-zero} states
the characteristic-zero consequence using the full geometric group.

\subsection{Earlier results and the contribution here}
\citet[Corollary~1.11(iii), pp.~147--148]{SaidiTamagawa2009}
proved almost injectivity for the geometrically prime-to-$p$ group
of a hyperbolic curve over a finite field. Their
Remark~3.14, pp.~177--178, explicitly discusses the remaining question
of complete point separation. We use their
Lemma~1.7, p.~144, concerning section normalizers. Their
exceptional-set finiteness theorem is not a premise of the proof
given here: Lemma~\ref{lem-charp-support} instead places all possible
nonzero $p$-primary differences on a proper algebraic subfield.

Two more recent theorems have different group-theoretic hypotheses.
\citet[Definition~1.3, Theorem~1.13 and Corollary~1.14]{HoshiSawadaTsujimura2024}
study configuration spaces in positive characteristic and obtain
relative pro-prime-to-$p$ fibre statements over the full tame base.
The relative exact sequence proved in
Proposition~\ref{prop-charp-relative} has a proper pro-$\Sigma$ base
and completes only its cusp kernel at one prime. Passing from the
former base to the latter requires its own finite-quotient argument,
which is given below. \citet[Theorem~A(i), Theorem~1.8 and
Remark~1.8.1]{HoshiTsujimura2026} prove a point-injectivity result for
affine varieties using the full \'etale fundamental group and
Artin--Schreier evaluation, under a hypothesis providing a
degree-$p$ Galois extension of the field. Their conclusion does not
replace either the proper-curve assertion or the geometric
prime-to-$p$ assertion here. These comparisons concern the stated
theorems and their hypotheses; no claim of exhaustive priority is
needed for the argument.

The standard inputs are the smooth proper and tame specialization
theorems of SGA~1, curve cohomology and its trace pairing, finite-field
Kummer theory, the Weil bound, the Lang--N\'eron theorem, and the
section-normalizer lemma just cited. Each is identified where used.
The new argument is written out from relative configuration exactness
through cusp transport, comparison of all finite covers, recognition
of transported points, and their separation. This is an injectivity
result. It gives no assertion that every section is induced by a point,
and it does not classify separation for arbitrary smaller prime sets.

\section{Proof overview}
\label{sec-charp-overview}
The first problem is to turn a proposed equality of proper point
sections into information about functions with zeros and poles at
those points. Fix a prime $r\ne p$. For a point $P$, puncture $C$ at
$P$, and replace only the kernel of its map to the proper geometric
group by its maximal pro-$r$ quotient. The proper quotient still
contains every geometric prime different from $p$.
Propositions~\ref{prop-charp-relative}--\ref{prop-charp-boundary}
show that a conjugacy of the proper sections of $P,Q$ induces an
isomorphism of these two punctured arithmetic groups, over the
identity of the proper group and carrying one cusp to the other.
The needed fibre injection is proved by passing to a finite proper
cover that labels all punctures, where monodromy on first homology
has $r$-group image. A finite normal core then descends the resulting
quotient. Smooth proper lifting and tame specialization transfer the
argument to characteristic $p$.

An isomorphism of cusp groups must next recognize ordinary point
sections. At every open subgroup, Lemma~\ref{lem-charp-open} recovers
the full pro-$r$ group of the compactification. Its Frobenius action
gives the compactified point count, and cusp decomposition groups give
the deleted-point count. If an open subgroup contains a transported
point section, its corresponding cover therefore has a rational
point. Compactness over all such covers produces a compatible point,
as proved in Proposition~\ref{prop-charp-recognition}. This proves
recognition before assuming that the transported point has its
original label.

The proper sections of a point and its transported point have the
same Jacobian Kummer class. Over a finite field their difference is
therefore $p$-primary torsion. A nonzero fibre of the difference map
$C\times C\to J_C$ has at most two ordered pairs. An odd-primary
factor of $G_k$ can be chosen to fix every geometric $p$-primary
torsion point and cannot exchange a set of at most two elements.
It fixes all these exceptional pairs. Their coordinates lie in one
proper algebraic subfield $F\subsetneq\bar k$
(Lemma~\ref{lem-charp-support}), so every point outside $C(F)$ has
the same label after transport.

The central cusp extensions have the degree-one orientation class.
Consequently the cusp isomorphism is the identity on $\Z_r(1)$.
Its difference cocycle has residues $+1,-1$ at $P,Q$.
If $n[P-Q]=0$ and $\operatorname{div}(f)=n(P-Q)$, the difference
between $\kappa_r(f)$ and $n$ times this cocycle is a constant
class, by Proposition~\ref{prop-charp-orientation}. Evaluation at
every point whose label is unchanged shows that $f/a$ has trivial
$r$-adic Kummer class there, for one $a\in k^\times$.
The exact order $n$ makes $f/a$ a non-$r$th-power function.
Its Kummer cover would thus be geometrically connected but split
above all but a bounded number of points along a suitable tower of
finite constants. The Weil bound excludes this possibility.

Finally, smooth proper specialization proves the proper case over a
field finitely generated over $\F_p$. For affine genus zero a
multiplicative coordinate already separates points. For affine genus
one, a prime-to-$p$ isogeny creates more boundary points than a
function of the proposed $p$-power degree can take the value one at.
Section~\ref{sec-charp-extensions} gives all three arguments. The
finite field is used in the Frobenius point counts and the support
field; genus at least two is used in the configuration fibration and
the degree-two-pencil bound; the condition $r\ne p$ is used in
tame specialization and the separable Kummer cover.
""")

add(r"""
\section{Kummer classes and section normalizers}
\label{sec-charp-kummer}
This section records the arithmetic information extracted from equal
point sections and the normalizer fact needed to evaluate a cusp
isomorphism. For a semiabelian variety $G/K$ and a prime $\ell$
invertible in $K$, write $T_\ell G=\varprojlim_a G[\ell^a](\bar K)$
and let $\kappa_\ell$ denote the Kummer map. Cohomology with this
compact module is continuous cohomology; the Kummer class is formed
by choosing compatible division points.
""")
def kummer_edit(s,p):
 p=p.replace("Compatibility in $n$\nidentifies the displayed kernel with\n$\\bigcap_{(n,p)=1}nG(K)$; in characteristic zero use all positive $n$.",
  r"""The displayed kernel is therefore contained in
$\bigcap_{(n,p)=1}nG(K)$; in characteristic zero use all positive $n$.
We identify this intersection below and verify the converse directly.""")
 p=p.replace("the unit theorem and the principal\nfractional ideal group",
  "the unit theorem \\citep[Theorem~5.1, p.~85]{Milne2020} and the principal\nfractional ideal group")
 p=p.replace("extension of a constant field, rational points",
  "extension of a constant field, rational points")
 p=p.replace("constant-field trace has finite rational points over a finite field,\nand finitely generated points over a number field.",
  "constant field is taken algebraically closed in $K$, so the extension\nis regular. The trace has finite rational points over a finite field,\nand finitely generated points over a number field by Mordell--Weil\n\\citep[Example~2.4]{Conrad2006}.")
 return s,p
add(block("base","A.30","lemma","Kummer kernels",kummer_edit))
add(r"""
\begin{lemma}[Point classes and Kummer classes]\label{lem-charp-point-kummer}
Let $X/K$ be a smooth geometrically connected curve, let
$b,x\in X(K)$, and let $j:X\to G$ be a morphism to a semiabelian
variety with $j(b)=0$. If the point sections of $b,x$ are geometrically
conjugate in the geometrically prime-to-$p$ group in characteristic
$p$, then $\kappa_\ell(j(x))=0$ for every $\ell\ne p$.
For the full geometric fundamental group in characteristic zero,
the same conclusion holds for every prime.
\end{lemma}
\begin{proof}
Pull back $[\ell^a]:G\to G$ along $j$. It is a finite \'etale
torsor with group $G[\ell^a]$, and its geometric monodromy has
$\ell$-power order. A geometric path from $b$ to $x$ sends the
point $0$ in the fibre above $b$ to a division point $t_a$ of
$j(x)$. The discrepancy between the two Galois actions on that
path is sent to $\sigma(t_a)-t_a$, the Kummer cocycle. Changing
the path changes this by a coboundary. The covers and paths
are compatible as $a$ varies, so a path fixed by $G_K$ in the
stated quotient makes the Tate-module class zero. This applies
whether or not an individual pullback torsor is connected.
\end{proof}

For a smooth proper curve with a rational base point $b$, use the
Abel map $x\mapsto[x-b]$ to its Jacobian. For an open curve $U$
with smooth compactification $\bar U$ and split reduced boundary
$B$, use the generalized Jacobian $J_B$ and the same divisor map.
Its geometric points are degree-zero divisors supported away from
$B$, modulo principal divisors of functions equal to one at every
point of $B$; its kernel over $J_{\bar U}$ is the torus
$\mathbf G_m^{\,|B|-1}$. One obtains these descriptions by
equipping a degree-zero line bundle with a trivialization at the
boundary, modulo simultaneous scaling. They agree with
\citet[\S8]{MilneJacobian}. In characteristic $p$ this torus has
no nonzero geometric $p$-primary torsion.

\begin{lemma}[Section normalizers, Sa\"idi--Tamagawa]
\label{lem-charp-normalizer}
Let $C/L$ be a proper hyperbolic curve over a finite field, let
$\Sigma$ contain a prime different from $\operatorname{char}L$,
and let $\Pi_C^\Sigma$ be the arithmetic group with maximal
geometric pro-$\Sigma$ quotient and whole quotient $G_L$. If
$D\subset\Pi_C^\Sigma$ is a section subgroup, then
$N_{\Pi_C^\Sigma}(D)=D$.
\end{lemma}
\begin{proof}
The subgroup $D$ is closed, its arithmetic projection is injective,
and that projection is the open subgroup $G_L$ itself.
\citet[Lemma~1.7]{SaidiTamagawa2009} proves that the arithmetic
projection is injective on its commensurator, hence on its
normalizer. Since the normalizer contains $D$ and $D$ already
surjects onto $G_L$, it equals $D$.
\end{proof}

\section{The relative configuration sequence}
\label{sec-charp-configuration}
The purpose of this section is to compare two punctured groups without
asserting exactness of a full mixed-prime configuration fibre. If
$\Sigma$ is a set of primes, a finite $\Sigma$-group means one whose
order has all prime divisors in $\Sigma$, and a superscript $\Sigma$
means completion with respect to those finite quotients. Fix
$r\in\Sigma$. Over characteristic $p$, assume $\Sigma$ does not
contain $p$. The arithmetic group $\Pi_X^\Sigma$ is defined as in
Section~\ref{sec-charp-results}, with maximal geometric
pro-$\Sigma$ kernel $\Delta_X^\Sigma$ and whole quotient $G_K$.

For a complex smooth proper curve $C$ of genus $g\ge2$, and $P\in C$,
put
\[
 \Lambda=\pi_1(C-P),\quad
 \Gamma=\pi_1((C\times C)-\operatorname{diag}C),\quad
 B=\pi_1(C),\quad \Delta=B^\Sigma.
\]
These are initially topological fundamental groups. The second
projection has discrete fibre group $\Lambda$: the
Fadell--Neuwirth fibration and $\pi_2(C)=0$ give its exact sequence
\citep[\S2.1]{Bellingeri2004}.
""")
add(block("base","A.2","lemma","Free-fibre monodromy"))
add(block("base","A.3","proposition","Exactness with a single-prime cusp kernel"))
def specialization_edit(s,p):
 s=s.replace("its arithmetic\ncuspidally pro-$r$ group",
  "the arithmetic\ncuspidally pro-$r$ group $\\Pi_{C-P,\\crr}$")
 p=p.replace(r"\Pi_C",r"\Pi_C^\Sigma")
 p=p.replace("For the arithmetic assertion, write $\\Pi_C^\\Sigma$ for the geometrically\npro-$\\Sigma$ group over the unchanged $G_k$. The configuration group",
  r"""For the arithmetic assertion, $\Pi_C^\Sigma$ is the geometric
pro-$\Sigma$ quotient over the unchanged $G_k$. If
$N=\ker(K_F\to K_F^{(r)})$, put
$\Pi_{C-P,\crr}=\Pi_{C-P}^\Sigma/N$. The arithmetic configuration group""")
 p=p.replace("These statements\nare in the opened text at pages 288--290, corresponding to original\nmargin pages 389--392 of \\cite{LA_SGA1}.",
  "See \\citet[Expos\\'e~XIII, pp.~288--290]{LA_SGA1}; these are\npages 389--392 in the original marginal pagination.")
 p=p.replace("Expose","Expos\\'e")
 return s,p
add(block("base","A.4","proposition","Specialization and the arithmetic fibre",specialization_edit))
def boundary_edit(s,p):
 s=s.replace(r"\Pi_C",r"\Pi_C^\Sigma")
 p=p.replace(r"\Pi_C",r"\Pi_C^\Sigma")
 p=p.replace("of $\\sqrt[n]{(X,D)}$ is the gerbe of $n$-th roots of $N$ on $D$.",
  r"""of the root stack $\sqrt[n]{(X,D)}$ is the gerbe of $n$-th
roots of $N$ on $D$. The root stack parameterizes a line bundle
with a section whose $n$th tensor power is the line bundle
$\mathcal O_X(D)$ with its canonical section.""")
 p=p.replace("This is the opened\nstatement at pages 315--316, original margin page 429, of \\cite{LA_SGA1}.",
  "See \\citet[Expos\\'e~XIII, pp.~315--316, original margin p.~429]{LA_SGA1}.")
 p=p.replace("Sending one pair\nto $1+e_{12},1+e_{23}$ in the upper-unitriangular group over $\\Z_r$\nand the others to one sends that boundary loop to $1+e_{13}$, of\ninfinite $r$-adic order.",
  r"""In the upper-unitriangular group over $\Z_r$, direct multiplication gives
\[
 [1+e_{12},1+e_{23}]=1+e_{13},\qquad
 (1+e_{13})^a=1+a e_{13}\quad(a\in\Z_r).
\]
Sending one handle pair to $1+e_{12},1+e_{23}$ and every other
handle to one therefore sends the boundary loop to an element
of infinite $r$-adic order.""")
 return s,p
add(block("base","A.5","proposition","The diagonal boundary and cusp transport",boundary_edit))
add(r"""
\section{Finite covers, compactification, and point recognition}
\label{sec-charp-recognition}
We now recover point sections from the punctured arithmetic group by
comparing all its finite covers. For $P\in C(k)$ write
\[
 F_P=\pi_1((C-P)_{\bar k})^\Sigma,\qquad
 K_P=\ker(F_P\longrightarrow\Delta_C^\Sigma),\qquad
 N_P=\ker(K_P\longrightarrow K_P^{(r)}).
\]
The \emph{cuspidally pro-$r$ group} $G_P$ is
$\Pi_{C-P}^\Sigma/N_P$. It maps to $\Pi_C^\Sigma$ with pro-$r$
kernel and keeps the whole arithmetic quotient. A cusp subgroup
means the image of the decomposition group at the missing point
on the normalization of a cover; its geometric subgroup is inertia.
All cusp conjugacies below are geometric conjugacies.
""")
def open_edit(s,p):
 p=r"""\begin{proof}
The subgroup $N$ is characteristic in $K$, hence normal in $F$.
Let $J\triangleleft I$ be open with $I/J$ a finite $r$-group.
Put $I_0=\operatorname{core}_F(I)$ and $J_0=J\cap I_0$.
Then $I_0$ is open normal in $F$ and contains $N$, while
$J_0\triangleleft I_0$ and $I_0/J_0$ is an $r$-group.
Let $M=\operatorname{core}_F(J_0)$. Only finitely many conjugates
occur because $J_0$ is open. As $I_0$ is normal in $F$,
$I_0/M$ embeds in the product of the conjugates of $I_0/J_0$,
so it is an $r$-group.

The image of $K$ in $F/I_0$ is an $r$-group, because
$N\subset I_0$ and $K/N$ is pro-$r$. Its image in $F/M$ is
an extension of this group by a subgroup of $I_0/M$, and is
therefore again an $r$-group. The defining property of $N$
implies that $K\to F/M$ kills $N$. Thus
$N\subset M\subset J_0\subset J$.
Every finite $r$-quotient of $I$ kills $N$, which proves the
assertion with its natural quotient map.
\end{proof}"""
 return s,p
add(block("base","A.14","lemma","Open subgroups at the cusp prime",open_edit))
def compact_edit(s,p):
 s=s.replace("$r\\in\\Sigma\\setminus\\{p\\}$, with no other restriction on $\\Sigma$.",
             "$r\\in\\Sigma\\subseteq\\{\\ell:\\ell\\ne p\\}$.")
 s=s.replace("In particular these assertions allow $p\\in\\Sigma$.","")
 p=p.replace("This tameness assertion places\nno restriction on the $p$-part of their proper deck groups.","")
 p=p.replace("Here is the full normal-core argument, including $p\\in\\Sigma$.",
             "We give the normal-core argument at this open level.")
 p=p.replace(r"\paragraph{Killing the actual boundary at the retained prime.}",
             r"\paragraph{Killing the boundary at the cusp prime.}")
 return s,p
add(block("successor","A.15","proposition","Compactification and Frobenius at every open level",compact_edit))
def recognition_edit(s,p):
 s=s.replace("$r\\in\\Sigma\\setminus\\{p\\}$. Write $G_P,G_Q$",
  "$r\\in\\Sigma\\subseteq\\{\\ell:\\ell\\ne p\\}$ and $P,Q\\in C(k)$.\nWrite $G_P,G_Q$")
 return s,p
add(block("successor","A.49","proposition","Recognizing points before their labels",recognition_edit))
add(r"""
\section{The orientation extension and Kummer evaluation}
\label{sec-charp-orientation}
This section converts a cusp-preserving isomorphism into a Kummer
identity for a function with prescribed zero and pole. Let $k$ be
finite of characteristic $p$, let $C/k$ be proper hyperbolic, and
let $r\in\Sigma\subseteq\{\ell:\ell\ne p\}$. All arithmetic groups
keep the whole $G_k$. For a rational point $A$, $G_A$ has the
meaning fixed in Section~\ref{sec-charp-recognition}.
""")
def orientation_edit(s,p):
 s=s.replace("Suppose $P,Q\\in C(k)$ and","Suppose $P,Q\\in C(k)$ are distinct and")
 s=s.replace(r"\tag{A.42.1}",r"\label{eq-charp-difference}")
 s=re.sub(r"\\\[(.*?)\\\]",lambda m:r"\begin{equation}"+m.group(1)+r"\end{equation}"
          if "eq-charp-difference" in m.group(1) else m.group(0),s,flags=re.S)
 s=s.replace("No assertion about exceptional points or transported point labels\nis used in this construction.","")
 p=p.replace("Such covers\nexist because a positive-genus Jacobian has nonzero prime-to-$p$\nTate module and the Abel map identifies its abelian covers.",
  r"""Such covers exist: a positive-genus Jacobian has a free
$\Z_r$-Tate module of positive rank, and its Abel map identifies
connected abelian covers of the curve with those of the Jacobian
\citep[Proposition~9.1]{MilneJacobian}.""")
 p=p.replace("proving (A.42.1).",r"proving \eqref{eq-charp-difference}.")
 p=p.replace("including $p=2$ and $r=2$ when $r\\ne p$.",
             "also when $p=2$, or when $r=2$ and $p\\ne2$.")
 p=p.replace("whose Frobenius\neigenvalues have complex absolute value $\\sqrt{\\#k}$; none is",
  "whose arithmetic Frobenius\neigenvalues have complex absolute value $\\sqrt{\\#k}$\n\\citep[Theorem~(1.6)]{Deligne1974}; none is")
 return s,p
add(block("successor","A.42","proposition","Central cusp extensions and the difference cocycle",orientation_edit))
def evaluation_edit(s,p):
 s=s.replace("Keep the hypotheses and notation of A.42.",
             "Keep the hypotheses and notation of Proposition~\\ref{prop-charp-orientation}.")
 s=s.replace(r"\tag{A.43.1}","")
 s=s.replace("There is no finiteness hypothesis on the set of points where\nthis same-label assumption holds.","")
 p=p.replace("Restrict (A.42.1)",r"Restrict \eqref{eq-charp-difference}")
 return s,p
add(block("successor","A.43","lemma","Evaluation at a point with unchanged label",evaluation_edit))
add(r"""
\section{A support field and separation over finite fields}
\label{sec-charp-separation}
We prove that the point recognition just obtained preserves all labels
outside one proper algebraic subfield. This supplies enough
evaluations for a contradiction with the Weil bound.

\begin{lemma}[Support of characteristic-primary differences]
\label{lem-charp-support}
Let $C/k$ be a proper hyperbolic curve over a finite field of
characteristic $p$, with Jacobian $J_C$, and put
\[
 B_C=\{R\in C(\bar k):\exists S\ne R,\ 
                         [R-S]\in J_C(\bar k)[p^\infty]\}.
\]
There is a proper algebraic subfield $k\subseteq F\subsetneq\bar k$
such that $B_C\subset C(F)$.
\end{lemma}
\begin{proof}
For every nonzero $t\in J_C(\bar k)$, the fibre
\[
             \{(R,S)\in C(\bar k)^2:[R-S]=t\}
\]
has at most two elements. Indeed, two pairs give
$R+S'\sim R'+S$. If these effective degree-two divisors agree,
the nonzero-difference condition forces the ordered pairs to agree.
Otherwise they give a degree-two pencil. A curve of genus at least
two has no degree-one pencil, so these distinct equivalent
degree-two divisors have no common point. A curve of genus at least
two has at most one such pencil: two distinct degree-two maps
would give a birational map to a curve of bidegree $(2,2)$ in
$\mathbf P^1\times\mathbf P^1$, whose arithmetic genus is one.
To justify birationality here, the degree of the induced map to
its image divides two; degree two would make both projections
degree one on the image and make the two pencils the same.
A purely inseparable degree-two map to $\mathbf P^1$ in
characteristic two would make the curve a Frobenius twist of a
rational curve, which is impossible in positive genus.
Thus the pencil is separable and has an involution $\iota$.
Its two fibre divisors give
$(R',S')=(\iota(S),\iota(R))$, the only possible second pair.

Let $f$ be the $p$-rank of $J_C$. Then $T_pJ_C\simeq\Z_p^f$,
and its finite quotients give the geometric $p$-power torsion.
Choose an odd prime $\ell\ne p$ not dividing
$|\operatorname{GL}_f(\F_p)|$, taking that order to be one when
$f=0$. The kernel of
$\operatorname{GL}_f(\Z_p)\to\operatorname{GL}_f(\F_p)$ is pro-$p$,
as its congruence filtration shows. The factor
$H=\Z_\ell\subset\widehat\Z=G_k$ therefore has trivial image
both in the finite group and in its pro-$p$ congruence kernel.
It fixes every geometric $p$-primary torsion point.

For a nonzero $p$-primary $t$, the group $H$ acts on the fibre
above $t$, a set of at most two ordered pairs. A pro-$\ell$
group with $\ell$ odd has no nontrivial action on that set.
Thus it fixes both coordinates of every such pair. Put
$F=\bar k^H$. Since $H\ne0$, this is a proper algebraic subfield,
and it contains every point of $B_C$. When $f=0$ the set is empty:
there is no nonzero geometric $p$-primary torsion, and the Abel
map of a positive-genus curve is injective. The latter fact follows
because a principal divisor $R-S$ for distinct points would define
a degree-one map to $\mathbf P^1$.
\end{proof}

\begin{proposition}[Separation from a support field]
\label{prop-charp-field-criterion}
Let $C/k$, $\Sigma$, $r$, and $G_P,G_Q$ be as in
Section~\ref{sec-charp-orientation}. Suppose
$\beta:G_P\simeq G_Q$ is an isomorphism over
$\operatorname{id}_{\Pi_C^\Sigma}$ preserving the cusp conjugacy
class. Suppose there is a proper algebraic subfield
$k\subseteq F\subsetneq\bar k$ such that every point outside
$C(F)$ is transported by $\beta$ to a section of that same point,
over each finite residue-field extension. Then $P=Q$.
\end{proposition}
\begin{proof}
Assume $P\ne Q$. The finite group $J_C(k)$ gives an exact order
$n>0$ of $[P-Q]$. Choose $f\in k(C)^\times$ with
$\operatorname{div}(f)=n(P-Q)$. Existence over $k$ follows from
the rationality of the principal divisor and Hilbert 90: if a
function is first chosen over a finite extension, its Galois
ratios are constants and can be removed by scaling.
Proposition~\ref{prop-charp-orientation} and
Lemma~\ref{lem-charp-evaluation} give an $a\in k^\times$ for which
\[
                 \kappa_{r,L}(f(R)/a)=0
\]
at every $L$-rational point $R$ outside $C(F)\cup\{P,Q\}$,
where $L/k$ is finite. The identity uses the integral multiple
$n[\chi]$; no division by $n$ is required.

The function $f/a$ is not an $r$th power in $\bar k(C)^\times$.
If $r\nmid n$, its valuations at $P,Q$ prove this. If $r\mid n$
and $f/a=b^r$, then
$\operatorname{div}(b)=(n/r)(P-Q)$, contrary to exactness of $n$.
The geometric class has the same order as the $k$-rational
class because $J_C(k)\hookrightarrow J_C(\bar k)$.
Consequently the smooth compactification $D$ of
$z^r=f/a$ is geometrically connected. It is a separable cover
of degree $r$, since $r\ne p$.

Choose a finite extension $L/k$ containing $\mu_r$.
Because $F$ is proper, some prime $\ell$ has bounded exponent
in the degrees of the finite subfields of $F$ over $k$.
Indeed $G_F$ is a nonzero closed subgroup of $\widehat\Z$,
so it has a nonzero, hence open, image in at least one
$\Z_\ell$-factor. Let $L_m/L$ have degree $\ell^m$. Then
\[
                   F_0=F\cap\bigcup_{m\ge0}L_m
\]
is a finite extension of $k$: its $\ell$-part is bounded by
that of $F/k$, and all other degree factors are bounded by
$[L:k]$. Thus every $F$-rational point lying in $C(L_m)$ lies
in the fixed finite set $C(F_0)$. Put $B=\#C(F_0)+2$.

For each of the remaining points $R\in C(L_m)$, the zero
$r$-adic Kummer class implies that $f(R)/a$ is an $r$th power
in $L_m$. This is a nonzero finite value, and $\mu_r\subset L_m$,
so there are exactly $r$ points of $D(L_m)$ above $R$. Hence
\[
                 \#D(L_m)\ge r\bigl(\#C(L_m)-B\bigr).
\]
Write $Q_m=\#L_m$. The Weil bounds
$|\#C(L_m)-(Q_m+1)|\le2g_C\sqrt{Q_m}$ and the analogous
bound for $D$ give
\[
 (r-1)(Q_m+1)\le(2g_D+2r g_C)\sqrt{Q_m}+rB.
\]
They apply to these smooth proper geometrically connected
curves \citep[formula~(1.5.1) and Theorem~(1.6)]{Deligne1974}.
The inequality is impossible as $m\to\infty$, proving $P=Q$.
The auxiliary prime $\ell$ may equal $p$ or $r$; only the
Kummer-cover degree must be prime to $p$.
\end{proof}

\begin{proposition}[The cuspidal criterion]\label{prop-charp-criterion}
Let $C/k$ be a proper hyperbolic curve over a finite field of
characteristic $p$, take $\Sigma=\{\ell:\ell\ne p\}$, and fix
$r\ne p$. A cusp-preserving isomorphism
$G_P\simeq G_Q$ over $\operatorname{id}_{\Pi_C}$, for
$P,Q\in C(k)$, implies $P=Q$.
\end{proposition}
\begin{proof}
Proposition~\ref{prop-charp-recognition} transports any
$R\in(C-P)(L)$, over a finite extension $L/k$, to a point
$T\in(C-Q)(L)$ whose proper section is geometrically conjugate
to that of $R$. Apply Lemma~\ref{lem-charp-point-kummer} to
the Abel map based at $R$ and then Lemma~\ref{lem-charp-kummer}.
They imply $[R-T]\in J_C(L)[p^\infty]$.
Lemma~\ref{lem-charp-support} therefore implies $T=R$ whenever
$R\notin C(F)$, for its fixed proper field $F$. In particular,
the hypothesis of Proposition~\ref{prop-charp-field-criterion}
holds at every such point over every finite extension. That
proposition gives $P=Q$.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm-charp-finite}]
It is enough to work over any one finite field $k$.
If the proper point sections of $P,Q\in C(k)$ are
geometrically conjugate, fix any prime $r\ne p$.
Propositions~\ref{prop-charp-arithmetic} and
\ref{prop-charp-boundary}, with
$\Sigma=\{\ell:\ell\ne p\}$, produce an isomorphism
$G_P\simeq G_Q$ over the identity of $\Pi_C$ preserving the
cusp conjugacy class. Proposition~\ref{prop-charp-criterion}
gives $P=Q$. The same argument applies over each finite
extension $L/k$, which proves the assertion as stated.
\end{proof}

\section{Grothendieck's pointed-cover condition}
\label{sec-charp-covering}
We express the conclusion in the covering language of
\citet[cote~149, scan~36]{Grothendieck}. The base of each cover is
specified explicitly, and $p$-torsion is interpreted as
$p$-primary torsion.
""")
def covering_edit(s,p):
 s=s.replace("This is the condition of cote 149, scan 36, with\n\\emph{$p$-torsion} understood as $p$-primary torsion.","")
 p=p.replace("Abelianization and \\statementref{A.30} give the torsion.",
  "Lemmas~\\ref{lem-charp-point-kummer} and\n\\statementref{A.30}, applied to the Jacobian of $D$, give the torsion.")
 p=p.replace("with a convention for the action on divisors.\nConsequently $\\operatorname{div}(u)-nR$ is $a$-invariant (replacing\n$a$ by its inverse changes no conclusion).",
  "where the action on functions is $a(u)=u\\circ a^{-1}$.\nThen $\\operatorname{div}(a(u))=a\\operatorname{div}(u)$, so\n$\\operatorname{div}(u)-nR$ is $a$-invariant.")
 p=p.replace("subgroups $N$ of $\\Delta_C$. They are stable",
  "subgroups $N$ of $\\Delta_C$. Such a system exists because this\ngeometric group is topologically finitely generated: intersect the\nfinitely many subgroups of each bounded index. They are stable")
 return s,p
add(block("base","A.31","proposition","Covering persistence and section collision",covering_edit))
add(r"""
\section{Finitely generated fields and affine curves}
\label{sec-charp-extensions}
We finish by passing from proper curves over finite fields to the
remaining cases, keeping track of the arithmetic quotient in
specialization.
""")
def fg_edit(s,p):
 p=p.replace("Expos\\'e XIII, Corollaries 2.9--2.10",
             "Expos\\'e XIII, Corollary 2.9 and \\S2.10")
 return s,p
add(block("base","A.32","proposition","Proper specialization to a finite field",fg_edit))
_,fg_proof=extract("base","A.33")
fg_proof=fg_proof[:fg_proof.index("\nIn characteristic zero use")]+r"""
Every finite extension of $K$ is again finitely generated over
$\F_p$, so the conclusion also holds after each such extension.
\end{proof}
"""
fg_proof=fg_proof.replace(r"\begin{proof}",r"\begin{proof}[Proof of Theorem~\ref{thm-charp-fg}]",1)
fg_proof=fg_proof.replace("A collision\nhas equal Kummer coordinates.",
 "By Lemma~\\ref{lem-charp-point-kummer}, a collision\nhas equal Kummer coordinates.")
fg_proof=fg_proof.replace("by \\statementref{A.30}. Choose $m$",
 "by Lemmas~\\ref{lem-charp-point-kummer} and\n\\statementref{A.30}. Choose $m$")
fg_proof=fg_proof.replace("The lifted collision supplies $P'=0,Q'$",
 "The path defining the collision sends the fixed lift of $P$\nto a fixed lift of $Q$, giving geometrically conjugate lifted sections\nand rational points $P'=0,Q'$")
fg_proof=fg_proof.replace("Its class in the generalized Jacobian $G_D$ is\n$p$-primary.",
 "By Lemmas~\\ref{lem-charp-point-kummer} and\n\\ref{lem-charp-kummer}, the class $[Q'-P']$ in the generalized Jacobian\n$G_D$ is $p$-primary.")
fg_proof=fg_proof.replace(r"\begin{proof}[Proof of Theorem~\ref{thm-charp-fg}]",
 r"""\begin{proof}[Proof of Theorem~\ref{thm-charp-fg}]
Suppose that two distinct points $P,Q\in X(K)$ have geometrically
conjugate sections.""",1)
add(clean(fg_proof))
add(r"""
\begin{corollary}[The characteristic-zero conclusion]
\label{cor-charp-characteristic-zero}
Let $K$ be finitely generated over $\Q$ and let $X/K$ be a
smooth geometrically connected hyperbolic curve. The map
\[
 X(K)\longrightarrow
 \operatorname{Sect}\bigl(\pi_1(X)/G_K\bigr)/
                      \pi_1(X_{\bar K})
\]
is injective. Here the geometric fundamental group is the full
profinite group.
\end{corollary}
\begin{proof}
Suppose $P,Q\in X(K)$ have geometrically conjugate sections.
After a finite extension, the smooth compactification and every
boundary point are defined over $K$. This preserves the collision
and distinctness of points. Take the Abel map based at $P$ into
the Jacobian when $X$ is proper, and into the generalized
Jacobian with reduced boundary otherwise.
Lemmas~\ref{lem-charp-point-kummer} and \ref{lem-charp-kummer}
give $[Q-P]=0$ in this group.

If the compactification has positive genus and $P\ne Q$, its
ordinary Jacobian would then have a principal divisor $Q-P$,
giving a degree-one function to $\mathbf P^1$, an impossibility.
If the genus is zero, hyperbolicity gives at least three
boundary points. The generalized-Jacobian equality would give a
degree-one function with divisor $Q-P$ and value one at each
of those distinct boundary points. A degree-one function takes
the value one only once. This is again impossible, so $P=Q$.
\end{proof}

\section{Scope and further questions}
Theorems~\ref{thm-charp-finite} and \ref{thm-charp-fg} concern
separation of point sections. The proofs do not construct a point
from an arbitrary section: the recognition argument begins with
an isomorphism that transports a section already known to come
from a point, and it obtains nonempty point sets on all
corresponding covers from that premise.

For a smaller geometric prime set, Kummer theory only confines a
potential difference to torsion at the omitted primes. The
support-field argument would require a nontrivial arithmetic
subgroup fixing that torsion and its difference fibres, or
another source of enough points with unchanged labels.
Proposition~\ref{prop-charp-field-criterion} makes this sufficient
condition precise. It is not a classification for arbitrary
prime sets. Likewise, the relative configuration sequence proved
here completes the cusp kernel at one prime; it makes no
left-exactness assertion for a full mixed-prime configuration fibre.
The question of which individual finite covers give especially
small separation witnesses remains distinct from universal
point injectivity.

\section*{Method and availability}
The mathematics and text were produced by GPT-6 Astra (OpenAI),
ChatGPT Pro mode, and checked by separate uses of the same model
on 30 November 2026. The runtime does not expose a separate
effort setting. The checks include complete source-guided proof
readings and explicit comparison of the primary references at
the locators cited above. No human has checked this paper.
The text is dedicated to the public domain under CC0~1.0.
The \href{\workbenchurl}{workbench} contains the source and
build program; the \href{\recordurl}{verification record}
describes the mathematical and editorial checks.

\begin{thebibliography}{99}
\bibitem[Bellingeri(2004)]{Bellingeri2004}
Bellingeri, P. (2004).
On presentations of surface braid groups.
\emph{Journal of Algebra, 274}(2), 543--563.
\href{https://doi.org/10.1016/j.jalgebra.2003.12.009}{doi:10.1016/j.jalgebra.2003.12.009}.
Author version: \href{https://arxiv.org/abs/math/0110129}{arXiv:math/0110129v2}.

\bibitem[Conrad(2006)]{Conrad2006}
Conrad, B. (2006).
\emph{Chow's $K/k$-image and $K/k$-trace, and the
Lang--N\'eron theorem}.
Author version, 22 February 2006.
\url{https://math.stanford.edu/~conrad/BSDseminar/refs/Kktrace.pdf}.

\bibitem[Deligne(1974)]{Deligne1974}
Deligne, P. (1974).
La conjecture de Weil. I.
\emph{Publications math\'ematiques de l'IH\'ES, 43}, 273--307.
\href{https://doi.org/10.1007/BF02684373}{doi:10.1007/BF02684373}.

\bibitem[Grothendieck(1981)]{Grothendieck}
Grothendieck, A. (1981).
\emph{La longue marche \`a travers la th\'eorie de Galois}.
Unpublished manuscript, cote~149, scans~35--36.
Archives Grothendieck, Universit\'e de Montpellier.
\url{https://grothendieck.umontpellier.fr/149.pdf}.

\bibitem[Grothendieck and Raynaud(2003)]{SGA1}
Grothendieck, A., \& Raynaud, M. (2003).
\emph{Rev\^etements \'etales et groupe fondamental
(SGA~1)}. Documents math\'ematiques, 3.
Soci\'et\'e Math\'ematique de France.
Recomposed edition of the 1971 text.
\href{https://arxiv.org/abs/math/0206203}{arXiv:math/0206203v2}.

\bibitem[Hoshi et al.(2024)]{HoshiSawadaTsujimura2024}
Hoshi, Y., Sawada, K., \& Tsujimura, S. (2024).
\emph{The anabelian geometry of configuration spaces of hyperbolic
curves in positive characteristic}.
RIMS preprint 1984.
\url{https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1984.pdf}.

\bibitem[Hoshi and Tsujimura(2026)]{HoshiTsujimura2026}
Hoshi, Y., \& Tsujimura, S. (2026).
\emph{On anabelian geometry in positive characteristic via
Artin--Schreier Galois evaluation}.
RIMS preprint 2007.
\url{https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS2007.pdf}.

\bibitem[Milne(2013)]{Milne2013}
Milne, J. S. (2013).
\emph{Lectures on \'etale cohomology} (Version 2.21).
\url{https://www.jmilne.org/math/CourseNotes/LEC.pdf}.

\bibitem[Milne(2021)]{MilneJacobian}
Milne, J. S. (2021).
\emph{Jacobian varieties}.
Author revision, 12 June 2021, of the chapter in
G. Cornell and J. H. Silverman (Eds.),
\emph{Arithmetic geometry} (1986, pp.~167--212).
\url{https://www.jmilne.org/math/xnotes/JVs.pdf}.

\bibitem[Milne(2020)]{Milne2020}
Milne, J. S. (2020).
\emph{Algebraic number theory} (Version 3.08).
\url{https://www.jmilne.org/math/CourseNotes/ANT.pdf}.

\bibitem[Sa\"idi and Tamagawa(2009)]{SaidiTamagawa2009}
Sa\"idi, M., \& Tamagawa, A. (2009).
A prime-to-$p$ version of Grothendieck's anabelian conjecture
for hyperbolic curves over finite fields of characteristic $p>0$.
\emph{Publications of the Research Institute for Mathematical
Sciences, 45}(1), 135--186.
\href{https://doi.org/10.2977/PRIMS/1234361157}{doi:10.2977/PRIMS/1234361157}.
\end{thebibliography}
\end{document}
""")
tex="\n".join(parts)
tex=re.sub(r"\bactual\s+","",tex)
for word in ("connected","geometric","point"):
 tex=tex.replace("an "+word,"a "+word)
tex=tex.replace("Actual covers","Covers")
tex=tex.replace("retains this inertia","preserves this inertia").replace("retains inertia","preserves inertia")
tex=tex.replace("retains the whole","keeps the whole").replace("retained","chosen")
tex=tex.replace("Corollaries 2.9--2.10","Corollary 2.9 and \\S2.10")
tex=tex.replace("sections supplied by","sections defined by")
tex=tex.replace("those supplied by","those defined by")
# Give source-derived bare statement references their ordinary printed names.
for label in set(LABELS.values()):
 kind="Theorem" if label.startswith("thm-") else "Lemma" if label.startswith("lem-") else "Proposition"
 tex=re.sub(r"(?<!~)\\ref\{"+re.escape(label)+r"\}",lambda m:kind+"~"+m.group(0),tex)
tex=tex.replace("Statements Theorem","Theorem").replace("Statements Proposition","Proposition")
tex=tex.replace("lemma Lemma","Lemma")
tex=tex.replace("and\nProposition~\\ref{prop-charp-boundary}","and\n\\ref{prop-charp-boundary}")
tex=re.sub(r"((?:Lemmas|Theorems|Propositions)~\\ref\{[^}]+\}(?:\s+and\s+|--))(?:Lemma|Theorem|Proposition)~",
           lambda m:m.group(1),tex)
units_bib=re.search(r"\\bibitem\[Milne\(2020\)\].*?(?=\n\\bibitem)",tex,re.S).group(0)
tex=tex.replace(units_bib+"\n","")
tex=tex.replace(r"\bibitem[Milne(2021)]",units_bib+"\n"+r"\bibitem[Milne(2021)]")
# Additional fully read sources consolidated into the new proof arrangement.
for key,number in (("base","A.1"),("base","A.15"),("base","A.17"),
                   ("base","A.18"),("base","A.19"),("base","A.20"),
                   ("base","A.21"),("successor","B.68")):
 extract(key,number)
(OUT/(STEM+".tex")).write_text(tex)
(OUT/(STEM+"_source_spans.json")).write_text(json.dumps(SPANS,indent=2)+"\n")
builder=(WORK/"papers/03_nilpotent/VOL_I_B_SECTIONS_03_nilpotent_build.py").read_text()
builder=builder.replace("VOL_I_B_SECTIONS_03_nilpotent",STEM)
builder=builder.replace("VOL_I_B_SECTIONS_nilpotent_build_","VOL_I_B_SECTIONS_charp_build_")
(OUT/(STEM+"_build.py")).write_text(builder)
print(json.dumps(dict(paper=str(OUT/(STEM+".tex")),lines=tex.count("\n"),source_bodies=len(SPANS)),indent=2))
