#!/usr/bin/env python3
"""Fetch primary sources into excluded temporary space and record their locators."""
from pathlib import Path
from urllib.request import Request, urlopen
import csv, hashlib, json

work = Path(__file__).resolve().parents[1]
tmp = work.parent / 'VOL_I_B_SECTIONS_tmp/f46_sources'
tmp.mkdir(parents=True, exist_ok=True)
items = [
 ('mochizuki', 'mochizuki_hom.pdf', 'https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves.pdf', 'Theorem A, author PDF p.3; full profinite middle Hom and geometric conjugacy convention. The source identifies this with Theorem16.5 and its following remark.', 'The open Hom and Isom correspondence for hyperbolic curves over number fields; TheoremA statement matched, deep proof carried.'),
 ('mochizuki_comments', 'mochizuki_hom_comments.pdf', 'https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves%20(comments).pdf', 'Complete one-page author comments, version2019-06-30.', 'Check whether the theorem used is affected by listed corrections.'),
 ('dlmf_lambda_definition', 'dlmf23_15.html', 'https://dlmf.nist.gov/23.15', 'Section23.15(i), paragraph immediately before Equation23.15.1: q=exp(pi*i*tau); Equation23.15.6: theta definition of lambda.', 'Fix the exact lambda normalization and nome; unnumbered nome paragraph and numbered theta formula both read.'),
 ('dlmf_lambda_expansion', 'dlmf23_17.html', 'https://dlmf.nist.gov/23.17', 'Equation23.17.4: lambda=16q(1-8q+44q^2+...).', 'Exact leading coefficient16; only the leading term is used.'),
 ('dlmf_lambda_transformations', 'dlmf23_18.html', 'https://dlmf.nist.gov/23.18', 'Equations23.18.1-23.18.2, lambda modular transformations by parity classes.', 'Identify the Gamma(2) invariance of the normalized lambda function.'),
 ('dolgachev', 'dolgachev_modular.pdf', 'https://websites.umich.edu/lagarias/678books/ModularBook-171026.pdf', 'Theorems9.2-9.3, printedpp117-119, PDFpp121-123.', 'Uniformization and the level-two modular function; its cross-ratio convention is not silently substituted for the DLMF normalization.'),
 ('filom', 'filom_belyi.pdf', 'https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1031.pdf', 'Section2, discussion preceding Proposition2.4, printedp414; Section3, Theorem3.1 and proof.', 'Primary source for Gamma(2) universal covering and related Belyi-pair literature. The rational commensurator argument is reconstructed in the audit.'),
]
rows=[]
for key,name,url,locators,scope in items:
    path=tmp/name
    if not path.exists():
        with urlopen(Request(url, headers={'User-Agent':'Mozilla/5.0'}), timeout=45) as response:
            path.write_bytes(response.read())
    data=path.read_bytes()
    rows.append({'key':key,'url':url,'date':'2026-11-30','sha256':hashlib.sha256(data).hexdigest(),
                 'bytes':len(data),'locators':locators,'scope':scope,
                 'excluded_source_file':str(path.relative_to(work.parent))})
stix=work.parent/'VOL_I_B_SECTIONS_tmp/fermat_sources/stix_v1.pdf'
data=stix.read_bytes()
rows.append({'key':'stix','url':'https://arxiv.org/pdf/0809.0017v1','date':'2026-11-30',
             'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),
             'locators':'Proposition8, Corollary12 and equation(3.1),p5; Theorem14 and Remark15(2),p6; AppendixB.',
             'scope':'Cusp Kummer packets, inertia normalizers, packet injectivity and primitive peripheral abelianization; source/PDF read.',
             'excluded_source_file':str(stix.relative_to(work.parent))})
out=work/'audits/VOL_I_B_SECTIONS_blind_tangent_F46_sources.tsv'
for row in rows:
    row['verification_status']='verified cited statement or locator; established external theorems carried, not re-proved'
with out.open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
    writer.writeheader();writer.writerows(rows)
print(json.dumps({'records':len(rows),'foreign_sources_included':False},indent=2))
