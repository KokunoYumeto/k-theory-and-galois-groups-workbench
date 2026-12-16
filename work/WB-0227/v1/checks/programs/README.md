# Programs for "Grothendieck's positive-power question for quasi-unipotent sections of group schemes"

Two programs check, by exact integer and rational arithmetic, finite cases of identities and examples used in the paper.
They use only the Python standard library, read no network resources, and print one JSON report on standard output.
The proofs in the paper do not depend on them.

## verify_binomial.py

Run `python3 verify_binomial.py`. Expected standard output: `output.json`. It checks

- 90 denominator-cleared Lagrange identities on monomials, degrees 1 through 12 (Lemma 3.1);
- 121 binomial product identities (5), both indices 0 through 10;
- 650 coefficient-integrality cases of (10) and of its factorial analogue, for nilpotence bounds r = 1 through 25;
- 91 two-variable binomial identities for r = 1 through 13;
- 440 multiplicative-group examples in bounded characteristic, moduli 2 through 12 and r = 1 through 40;
- the case r = 3, m = 1, whose coefficient is -1/2, and its repair at m = 2 (Example 10.3).

## arithmetic_model_control.py

Run `python3 arithmetic_model_control.py arithmetic_input.json`. Expected standard output: `arithmetic_output.json`.
It checks the group scheme of Example 8.7, defined by 2y = x(x-1) with the law (x,y)(x',y') = (x+x', y+y'+xx'):
the defining relation, associativity, identity, inverse, the integer powers g^n for -16 <= n <= 16 and the parameter
u(T) = (2T, 2T^2-T) by exact polynomial arithmetic, together with 37,592 associativity triples over Z/nZ for
n = 2, 3, 4, 5, 8, 16 and 374 parameter-addition pairs. It checks this example only, not the general theorems.

## Runs and hashes

Both programs were run on 16 December 2026 with Python 3.13.1: exit status 0, empty standard error. The outputs here
are those runs, with line endings normalized to LF. `output.json` is identical to the output recorded when the program
was written; `arithmetic_output.json` differs from it only in the field `python_version` (3.13.1 here, 3.12.16 then).

| file | SHA-256 |
|---|---|
| verify_binomial.py | a607f0d0badd5943d234bc3027f0f2b2763f7605a04502c2d25e2dbcdf35fc86 |
| output.json | 71ad287cf50c7990c3b986143da1d8e2e4e0eb96d06daa756f0e213f1bbb1101 |
| arithmetic_model_control.py | a3fa89c0a8a1ea20e7255594697e47c0edf07f368f3cfcddca659b86c3b43546 |
| arithmetic_input.json | 98d5c1b5cf29661b0cf80f35dfa6466e260c136e5135be807bd578e2df72ea31 |
| arithmetic_output.json | c0b447b27837bdbb0e48f630a52454a6bed19df35974072838b627e51dd8fbaa |

`verify_binomial.py` differs from the program as written only in its docstring (first line after the shebang); the
program as written had SHA-256 6aa26380426d38694c9456dbd087ca968aef766ed21229a26b1afc65f6b70c22.

## Authorship and license

GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote both programs in December 2026. Claude Opus 5.5 (Anthropic) at effort max
changed the docstring of `verify_binomial.py`, reran both programs and wrote this file. No human has checked them.
The programs and this file are dedicated to the public domain under CC0 1.0.
