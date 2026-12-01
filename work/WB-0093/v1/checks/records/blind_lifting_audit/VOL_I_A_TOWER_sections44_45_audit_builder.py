"""Freeze a scoped proof-aware audit; never write the author's growing source."""
from pathlib import Path
import csv
import datetime
import hashlib
import json
import re

OUT = Path(__file__).resolve().parent
WORKSPACE = OUT.parents[2]
BASE = "VOL_I_A_TOWER_sections44_45"
TMP = WORKSPACE / "tmp/blind_lifting_audit"
EXT = WORKSPACE / "tmp/external/blind_lifting_audit"
ROOT = WORKSPACE / "VOL_I_A_TOWER"
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def rel(path):
    return str(path.relative_to(WORKSPACE))


def tsv(suffix, rows):
    with (OUT / f"{BASE}_{suffix}.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main():
    capture = json.loads((TMP / "snapshot_metadata.json").read_text())
    source_path = WORKSPACE / capture["sections"][0]["source_path"]
    source = source_path.read_bytes()
    headings = list(re.finditer(rb"^## ([0-9]+)\.[^\r\n]*", source, re.M))
    current = {}
    for i, match in enumerate(headings):
        number = int(match.group(1))
        end = headings[i + 1].start() if i + 1 < len(headings) else len(source)
        if 34 <= number <= 45:
            current[number] = source[match.start():end]

    previous_root_hashes = {
        39: "9bc2cd68283a1e2f57698709bae199bb38d3b14b01ffa8df00caf4d2e7305c29",
        40: "2320c11eaf3d33eac04a4de8515fb2e4bef3af69da2eff3a1813db51cb6f869c",
        41: "d0e7328895b0798baf8edf112186eb5786139e0a7f6d83120914a603372c4044",
        42: "75037c55ad350077d4a8b6a79b81a51347c3871167169b106b943b1c911706e6",
        43: "66627754212b0875f117b3c20de94171edc2ff5b69eda7c49f327963e0f42709",
    }
    section_rows = []
    for captured in capture["sections"]:
        number = captured["section"]
        old = (WORKSPACE / captured["snapshot_path"]).read_bytes()
        assert hash_bytes(old) == captured["sha256"]
        new = current[number]
        if number == 45:
            assert new == old + b"\n"
            relation = "current_bytes = captured_bytes + one LF byte (hex 0a)"
        else:
            assert new == old
            relation = "current_bytes = captured_bytes"
        prefix = f"## {number}. ".encode()
        assert new.startswith(prefix) and new.endswith(b"\n")
        root_style = new[len(prefix):-1]
        prior_hash = previous_root_hashes.get(number, "")
        if prior_hash:
            assert hash_bytes(root_style) == prior_hash
        section_rows.append({
            "section": number,
            "role": "new_theorem_audit" if number >= 44 else "read_dependency",
            "source_path": captured["source_path"],
            "source_start_line": captured["start_line"],
            "source_end_line_at_capture": captured["end_line"],
            "read_scope": "entire section",
            "captured_bytes": len(old),
            "captured_heading_inclusive_sha256": hash_bytes(old),
            "current_bytes": len(new),
            "current_heading_inclusive_sha256": hash_bytes(new),
            "exact_byte_relation": relation,
            "root_review_convention": "Remove ASCII prefix '## N. '; retain title; remove final LF",
            "current_root_review_style_sha256": hash_bytes(root_style),
            "previous_root_review_hash": prior_hash,
            "previous_root_review_hash_match": "true" if prior_hash else "not compared",
            "audit_limit": (
                "Full new argument audited" if number >= 44 else
                "Read completely; audited the dependency maps used by Sections 44-45, "
                "not a new certification of every earlier character or vanishing claim"
            ),
        })
    for selected in capture["selected_additional_reads"]:
        path = WORKSPACE / selected["snapshot_path"]
        assert sha(path) == selected["sha256"]
        actual = b"".join(source.splitlines(keepends=True)[selected["start_line"]-1:selected["end_line"]])
        assert actual == path.read_bytes()
        section_rows.append({
            "section": selected["section"],
            "role": "selected_generator_conventions",
            "source_path": selected["source_path"],
            "source_start_line": selected["start_line"],
            "source_end_line_at_capture": selected["end_line"],
            "read_scope": "selected lines, including all of Section 21.1",
            "captured_bytes": selected["bytes"],
            "captured_heading_inclusive_sha256": selected["sha256"],
            "current_bytes": len(actual),
            "current_heading_inclusive_sha256": hash_bytes(actual),
            "exact_byte_relation": "current_selected_bytes = captured_selected_bytes",
            "root_review_convention": "",
            "current_root_review_style_sha256": "",
            "previous_root_review_hash": "",
            "previous_root_review_hash_match": "not compared",
            "audit_limit": "Only the displayed Gamma, F, a,b,q,x,y conventions used",
        })
    tsv("SECTION_HASHES", section_rows)

    receipts = json.loads((EXT / "fetch_receipts.json").read_text())
    for receipt in receipts:
        if receipt.get("path"):
            path = WORKSPACE / receipt["path"]
            assert sha(path) == receipt["sha256"]
            assert path.stat().st_size == receipt["bytes"]
    (OUT / f"{BASE}_source_receipts.json").write_text(json.dumps({
        "recorded_at_utc": NOW,
        "receipts": receipts,
        "interpretation": "Only pdf_downloaded entries hash an article PDF. Non-PDF responses never identify article bytes.",
    }, indent=2) + "\n")

    ns_archive = WORKSPACE / "tmp/external/NikolovSegal2007/source.archive"
    ns_tex = WORKSPACE / "tmp/external/NikolovSegal2007/files/main.tex"
    kuny = EXT / "Kunyavskii_2010_Bogomolov.pdf"
    assert sha(kuny) == "2781c104f40ee6123be36060fdeef977b870a67076e1d9a055fdb62e460ccbb8"
    assert sha(ns_archive) == "2c85a88c120cf3e56a09b8a320516c79f4479a3b4d83cdb932b3873965bfca2d"
    sources = [
        {
            "source_id": "BLA-K",
            "citation": "B. Kunyavskii, The Bogomolov Multiplier of Finite Simple Groups, Progress in Mathematics 282 (2010), 209-217",
            "url": "https://u.math.biu.ac.il/~kunyav/bogomolov-final.pdf",
            "exact_read_locator": "Section 2.3(3), printed pp.213-214 / zero-based P4-P5; proof of Lemma 3.3, p.216 / P7",
            "primary_retrieval_refs": "turn716591732view0;turn704077725view0;turn704077725view1",
            "local_source_path": rel(kuny),
            "source_sha256": sha(kuny),
            "additional_artifact": "Rendered P4 and P5 inspected under tmp/external/blind_lifting_audit",
            "additional_artifact_sha256": "",
            "byte_status": "article PDF downloaded and hashed",
            "use": "Abelian alternating/sporadic outer groups; normal diagonal subgroup, cyclicity/prime support, field-graph quotient",
            "exact_orders_or_outer_splitting_used": "false",
            "status": "Opened and matched at the stated structural scope",
        },
        {
            "source_id": "BLA-NS",
            "citation": "N. Nikolov and D. Segal, On finitely generated profinite groups, II: products in quasisimple groups, Annals of Mathematics 165 (2007), 239-273",
            "url": "https://arxiv.org/pdf/math/0604400",
            "exact_read_locator": "Theorem 1.1, numbered PDF p.1 / P0; main.tex lines44-91,179-249,357-439; selected Section2 structure statements",
            "primary_retrieval_refs": "turn716591732view1;turn716591732view2",
            "local_source_path": rel(ns_archive),
            "source_sha256": sha(ns_archive),
            "additional_artifact": rel(ns_tex),
            "additional_artifact_sha256": sha(ns_tex),
            "byte_status": "Previously downloaded primary machine-readable source archive and main.tex rehashed",
            "use": "Absolute twisted-commutator constant for arbitrary automorphisms of all finite quasisimple groups; field/graph structure corroboration",
            "exact_orders_or_outer_splitting_used": "false",
            "status": "Primary PDF and journal page opened; exact source statement and selected structure passages read",
        },
        {
            "source_id": "BLA-ZS",
            "citation": "A. E. Zalesskii and V. N. Serezhkin, Linear groups generated by transvections, Math. USSR-Izv.10 (1976),25-46",
            "url": "https://www.mathnet.ru/links/a95c7c9f45d6ec3092f7b71e87bd3ba7/im1762_eng.pdf",
            "exact_read_locator": "Main theorem printed p.25 / zero-based P0; statements1.8-1.10 printed p.28 / P3",
            "primary_retrieval_refs": "turn611964645view0;turn772447892view0",
            "local_source_path": "",
            "source_sha256": "",
            "additional_artifact": f"{BASE}_source_receipts.json",
            "additional_artifact_sha256": "",
            "byte_status": "Primary English PDF opened in web retrieval; direct download returned HTML, so no PDF hash asserted",
            "use": "Irreducible transvection subgroup over F5 in dimension greater than 2 is linear or symplectic; Section43 dependency",
            "exact_orders_or_outer_splitting_used": "not applicable",
            "status": "Exact theorem hypotheses and field restriction matched; classification proof accepted as published input",
        },
    ]
    tsv("SOURCES", sources)

    obligations_data = [
        ("BLA001","44.1 arithmetic","PASS","Order of five modulo m0 is 2t; m0 odd and greater than120; t prime gives only divisors 1,2,t,2t."),
        ("BLA002","44.1 Fermat identification;21.1 conventions","PASS","a maps to (12), b to x0(123); (ab)^2=x0^-1; F maps onto deck group with kernel L_n."),
        ("BLA003","44.1 compact character lines","PASS","Covering chain map and three boundary fillings give one line exactly when all three character entries are nonzero."),
        ("BLA004","44.1 transposition sign and reduction","PASS","Swapping the explicit regular differentials gives minus the exchanged differential; prime-to-five idempotents preserve ranks and sign."),
        ("BLA005","44.1 annihilator and beta0","PASS","Nonzero D0-map forces alpha|A0 to have fourth power one; beta0=4alpha has order m0 and Frobenius length 2t."),
        ("BLA006","44.1 free line orbits and quotient homology","PASS","Actual B0 action descends through A0; transport supplies permutation basis; averaging/quotient-chain map gives invariant genus."),
        ("BLA007","44.2 trivial or moving position","PASS","The beta triple4(4,-5,1) has distinct nonzero entries and full Frobenius length; free orbits give g>=t/6."),
        ("BLA008","44.3 lift over the repeated-coordinate swap","PASS","g=ds, eigenvalue-alpha(d) lies in F5*, so beta0(d)=1; g^2 lies in A0."),
        ("BLA009","44.3 six-character exclusion","PASS","At most3 coordinate-zero exclusions and at most 1 orbit-length<=2 exclusion; the latter would force m0 to divide nonzero 24(k-l) of absolute value<=120."),
        ("BLA010","44.3 fixed annihilator alternatives","PASS","For T fixed by s, psi(d)=+-1; a negative value supplies many invariant lines, while all positive values give zero invariants."),
        ("BLA011","44.4 cyclic outer map and threshold","PASS","rho(V)=C5 yields the exact D0-character and quotient map; gap gives genus0 or at leastD."),
        ("BLA012","38.1 and Nikolov-Segal input","PASS","Exact positive commutator expansion is the cited twisted-commutator form; absoluteD corrects every simple-kernel defect while fixing peripheral lifts."),
        ("BLA013","42-43 framed genus-zero dependency","PASS","Cocycle matrices, primitive normal transvection action, field-size dimension bound, powered twists and independent inactive-path adjustments give exact framed transport."),
        ("BLA014","45.1 outer classification input","PASS","Normal diagonal quotient map places the derived group in a cyclic subgroup for linear/unitary type, and makes its order prime to five otherwise."),
        ("BLA015","45 three factor-stabilizer cases","PASS","rho(V)=1, nonzero image in Aab, or nonzero image inside A' are exhaustive; A' embeds in Out(S)' and exponent five makes the cyclic image C5."),
        ("BLA016","34 and39 centralizer case","PASS","Canonical V0 centralizer maps isomorphically to V, gives the automorphism lift, fixes q, and supplies the required elliptic centralizer adjustments."),
        ("BLA017","38.2 and42.5 induction","PASS","Transversal embedding is the full pullback over Q; induced coordinates have the correct outer image and kernel-conjugate cycle products."),
        ("BLA018","39.2 and 45 final assembly","PASS","Independent orbit discrepancies prove the fibre-product isomorphism; common quotient elliptic conjugators and kernel cusp corrections assemble."),
        ("BLA019","45 scope","PASS_at_single_extension_scope","No generation or compatible later-layer induction is inferred; no cofinal lift, actual H1 sign value, or Main A completion is certified."),
    ]
    obligations = [{
        "obligation_id": oid,
        "source_locator": locator,
        "disposition": disposition,
        "proof_aware_evidence": evidence,
        "audit_file": f"{BASE}_audit.md",
        "current_check_not_historical": "true",
    } for oid, locator, disposition, evidence in obligations_data]
    tsv("OBLIGATIONS", obligations)

    reviews = [
        ROOT/"records/VOL_I_A_TOWER_independent_sections36_38_root_review.md",
        ROOT/"records/VOL_I_A_TOWER_independent_sections39_41_root_review.md",
        ROOT/"records/VOL_I_A_TOWER_independent_sections42_43_root_review.md",
    ]
    events = [
        ("BLA-44","complete_proof_aware_read","Section 44 genus gap, all cases","PASS",f"{BASE}_audit.md sections2-5"),
        ("BLA-45","complete_proof_aware_read","Section 45 every single semisimple-kernel weak lift","PASS_at_single_extension_scope",f"{BASE}_audit.md sections6-8"),
        ("BLA-DEPS","dependency_read_and_map_check","Entire Sections 34-43, selected 21.1, three supplied root reviews","PASS_at_used_dependency_scope",f"{BASE}_SECTION_HASHES.tsv"),
        ("BLA-SOURCES","primary_sources_opened_and_matched","Kunyavskii structural fact; Nikolov-Segal and Zalesskii-Serezhkin exact hypotheses","PASS_at_recorded_source_scope",f"{BASE}_SOURCES.tsv"),
        ("BLA-BYTES","exact_section_and_source_hash_check","Twelve numbered sections plus one selected read; previous 39-43 review hashes; source bytes","PASS",f"{BASE}_SECTION_HASHES.tsv"),
        ("BLA-LIMIT","scope_audit","Generation, arbitrary further kernels, central Frattini layers and full compatible realization","not_established_by_these_sections",f"{BASE}_audit.md section8"),
    ]
    tsv("CHECK_EVENTS", [{
        "event_id": eid,
        "event_kind": kind,
        "scope": scope,
        "result": result,
        "evidence": evidence,
        "worker": "GPT-6 Astra Pro (OpenAI)",
        "effort": "Inherited and not exposed",
        "audit_type": "proof-aware",
        "recorded_at_utc": NOW,
    } for eid, kind, scope, result, evidence in events])

    inputs = []
    for row in capture["sections"]+capture["selected_additional_reads"]:
        inputs.append((WORKSPACE/row["snapshot_path"],"temporary selected author-section snapshot; source locator and hash in SECTION_HASHES"))
    inputs += [(p,"root dependency review read in full") for p in reviews]
    inputs += [
        (TMP/"snapshot_metadata.json","section capture metadata"),
        (kuny,"primary PDF; specified pages read and two pages visually inspected"),
        (ns_archive,"primary source archive identity"),
        (ns_tex,"primary machine-readable source; selected exact passages read"),
        (EXT/"fetch_receipts.json","source download receipts"),
        (EXT/"Kunyavskii_page_index_4.png","rendered primary page 213 inspected"),
        (EXT/"Kunyavskii_page_index_5.png","rendered primary page 214 inspected"),
    ]
    tsv("INPUT_MANIFEST", [{
        "path":rel(path),"bytes":path.stat().st_size,"sha256":sha(path),"scope":scope,
    } for path,scope in inputs])

    receipt = {
        "worker":"GPT-6 Astra Pro (OpenAI)",
        "effort":"Inherited and not exposed",
        "audit_type":"proof-aware",
        "frozen_at_utc":NOW,
        "verdict":"PASS for Sections 44 and 45 at their stated genus-gap and single semisimple-kernel weak-lift scopes",
        "audit_sha256":sha(OUT/f"{BASE}_audit.md"),
        "source_path":rel(source_path),
        "source_whole_file_sha256_at_initial_capture":capture["source_sha256"],
        "source_whole_file_sha256_at_audit_freeze":hash_bytes(source),
        "source_whole_file_read_scope":"Only the recorded selected sections were exposed; whole-file hashes are provenance only",
        "section44_current_sha256":hash_bytes(current[44]),
        "section45_initial_sha256":capture["sections"][-1]["sha256"],
        "section45_current_sha256":hash_bytes(current[45]),
        "section45_exact_byte_relation":"Current slice is original slice plus one LF byte; no other byte differs",
        "numbered_sections_read_in_full":list(range(34,46)),
        "additional_selected_read":"Section 21.1 and adjoining opening definitions, source lines 1368-1418",
        "obligations":len(obligations),
        "check_events":len(events),
        "primary_sources":len(sources),
        "outstanding_obligations_inside_sections44_45":[],
        "not_established":["surjectivity of the weak finite lift","compatible lifts through arbitrary later kernels","cofinal full realization","nonzero actual H1 character value","completion of Main A"],
        "finite_computational_proof_claim":False,
        "source_bytes_copied_into_deliverable":False,
        "author_or_shared_files_edited":False,
        "remote_saves":False,
        "exposure":"Proof-aware; no existing Main A manuscript or other isolated worker reconstruction read; no hints sent to them",
    }
    (OUT/f"{BASE}_FREEZE.json").write_text(json.dumps(receipt,indent=2)+"\n")
    outputs=sorted(p for p in OUT.iterdir() if p.is_file() and p.name.startswith(BASE)
                   and p.name!=f"{BASE}_MANIFEST.tsv")
    tsv("MANIFEST",[{"filename":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in outputs])
    print(json.dumps(receipt,indent=2))


if __name__=="__main__":
    main()
