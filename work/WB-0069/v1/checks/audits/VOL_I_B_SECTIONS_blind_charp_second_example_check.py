"""Independent arithmetic checks for an abelian-only obstruction.
Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Effort setting not exposed. Date: 30 November 2026.
No computation here claims equality of full nonabelian point sections.
"""
import json
from pathlib import Path

def multiply(a, b, degree, modulus):
    z = 0
    while b:
        if b & 1:
            z ^= a
        b >>= 1
        a <<= 1
        if a & (1 << degree):
            a ^= modulus
    return z

def inverse(a, degree, modulus):
    assert a
    q = 1 << degree
    for b in range(1, q):
        if multiply(a, b, degree, modulus) == 1:
            return b
    raise AssertionError("No inverse")

def check_field(degree, modulus):
    q = 1 << degree
    affine = []
    for x in range(q):
        if x in (0, 1):
            continue
        f = x ^ inverse(x, degree, modulus) ^ inverse(x ^ 1, degree, modulus)
        ys = [
            y for y in range(q)
            if (multiply(y, y, degree, modulus) ^ y) == f
        ]
        affine.append({"x": x, "f": f, "y_solutions": ys})
    # The smooth projective normalization has one rational ramified point
    # over each of the three rational simple poles 0, 1, infinity.
    total = 3 + sum(len(row["y_solutions"]) for row in affine)
    return {"degree": degree, "field_order": q, "affine_nonpole_fibers": affine,
            "ramified_rational_points": 3, "smooth_projective_point_count": total}

out = {
    "curve": "Smooth projective normalization of y^2+y=x+1/x+1/(x+1) over F_2",
    "scope": "Abelian obstruction only; no full nonabelian equality computed",
    "fields": [check_field(1, 0b11), check_field(2, 0b111)],
}
assert out["fields"][0]["smooth_projective_point_count"] == 3
assert out["fields"][1]["smooth_projective_point_count"] == 3
n1, n2 = [x["smooth_projective_point_count"] for x in out["fields"]]
b2 = (n2 - n1) // 2
eff2 = n1 * (n1 + 1) // 2 + b2
# For genus 2, Riemann--Roch: every degree-2 class is effective;
# the canonical class has q+1=3 effective rational representatives, all
# other classes have exactly one. Thus subtract q=2 excess representatives.
out["divisor_check"] = {
    "closed_points_of_degree_2": b2,
    "effective_rational_divisors_of_degree_2": eff2,
    "jacobian_F2_order_by_Riemann_Roch": eff2 - 2,
    "torsion_divisors": ["div(x)=2(P0-Pinf)", "div(x+1)=2(P1-Pinf)"],
    "jacobian_group_conclusion": "(Z/2Z)^2, by nonzero distinct order-2 classes",
}
assert eff2 - 2 == 4
dest = Path(__file__).with_name("VOL_I_B_SECTIONS_blind_charp_second_example_check.json")
dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))

