# PXD005941 SDRF annotation report

## Study
CLL exosomes - S100-A9 protein in exosomes from chronic lymphocytic leukemia cells promotes NF-kB activity during disease progression. Prieto et al., Blood 2017;130(6):777-788, PMID 28596424, DOI 10.1182/blood-2017-02-769851 (PX record and Europe PMC both link it; the PRIDE project record carries this reference). The paper is not in PMC (isOpenAccess N); a Uruguayan repository copy (hdl.handle.net/20.500.12008/31377) timed out in the cloud browser. Methods and any sample table were therefore NOT read; only the abstract (Europe PMC) and PRIDE protocols were used.

## Scope, evidence and decisions
sandbox. 19 rows (19 RAW, label-free, 1 row per file), templates ms-proteomics v1.1.0 + human v1.1.0, validates with parse_sdrf for each template (structural only, OLS deps absent) and sdrf_review.py prints [OK].

Deposited-vs-annotated: files/all (PRIDE v3, all entries carry PXD005941) lists 19 RAW + 19 .txt PatternLab/Comet outputs (note: 18 SEARCH + CLL2ddp.txt typed OTHER). There is NO CLL2ddp.raw, so CLL2ddp.txt has no run and is not annotated. All 19 RAW are annotated: dt (1,2,03,4,5), ddp (1,03,4,5), Td (06-10), Tp (06-10). The cached/PX file list agrees.

STATED (PRIDE protocols, PX record): human plasma-derived exosomes of CLL patients; LTQ Velos (data-processing protocol text; PX/PRIDE field says "LTQ", the text is more specific); DDA top 10; Comet + PatternLab 3.2.0.3 spectrum counting; nano-HPLC 75 min gradient; no fractionation stated (fraction 1). Abstract: indolent vs progressive CLL, and within-patient onset vs progression.

INFERRED / unresolved (why sandbox):
- Run-name suffix codes (dt, ddp, Td, Tp) and numeric prefixes are not decoded anywhere I could read. I did NOT assert patient, indolent/progressive or time-point meaning. Each run is its own source (biological replicate 1) and the raw code suffix is carried verbatim in factor value[sample code suffix]. A reviewer with the paper can relabel.
- comment[cleavage agent details] = Trypsin is INFERRED (not in PRIDE text; required, "not available" not allowed). Verify against paper Methods.
- age, sex: not available (no per-sample table accessed). disease = B-cell chronic lymphocytic leukemia (MONDO:0004948, verified in OLS; the PRIDE dropdown says "acute leukemia", which contradicts title/abstract and was rejected; controls, if any, are unknown).
- organism part = blood plasma (UBERON:0001969, verified); material type = organism part (closest allowed value; the analyte is plasma exosomes).
- Modification parameters, collision energy, dissociation method, tolerances: not available (no Comet params file read; FTP listing timed out). PRIDE says "No PTMs" which is not evidence about the search settings. A Carbamidomethyl fixed mod is likely but is not asserted.
- Isolation: exosomes by ultracentrifugation + Optiprep flotation (stated) - no matching SDRF column used.

Instrument accession verified in OLS: LTQ Velos MS:1000855. Acquisition PRIDE:0000627.

## Review status
pending
