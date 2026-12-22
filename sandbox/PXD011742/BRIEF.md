# PXD011742 SDRF annotation report

## Study
Mechanism of 17-beta Estradiol Stimulated Integration of Human Mesenchymal Stem Cells in Heart Tissue (Mihai et al., J Mol Cell Cardiol 2019, PMID 31201797, DOI 10.1016/j.yjmcc.2019.06.007). The Europe PMC record carries a PRIDE cross-reference and the PX record links this paper. The paper is closed access (not in PMC), so Methods were NOT read; evidence is the PX record and the PRIDE project text only.

## Scope, evidence and decisions
sandbox: 18 rows x 32 cols, templates ms-proteomics + human (v1.1.0). Validated with parse_sdrf per template (no errors; OLS ontology validation unavailable offline, accessions checked live in OLS) and sdrf_review.py [OK].

Deposited vs annotated: PX record lists 18 raw, 18 mgf, 18 msf, 18 mzid.gz, named MSC_{C,E2}_{509,1309,2709}_{1,2,3}. All 18 raw are annotated (label-free, 1 file = 1 row). The PRIDE FTP listing timed out in the cloud browser (twice), so the file list is from the ProteomeCentral PROXI record only and was not cross-checked against the FTP folder; raw headers and the .msf search settings could not be read.

Stated: human Wharton's jelly-derived MSC; estradiol (E2) vs control; label-free MS1 quantification (Sieve); Proteome Discoverer 1.4 / Mascot 2.5.1; carbamidomethyl C fixed, oxidation M and deamidation N/Q variable (PRIDE data-processing text); LTQ Orbitrap Velos Pro, Top12 DDA, 60k, EASY-nLC II (PRIDE sample protocol text).

INFERRED (reason for sandbox):
- File-name key. C = control, E2 = estradiol is inferred from the names and the study design. 509/1309/2709 are treated as three independent biological replicates (bio rep 1/2/3) and the trailing _1/_2/_3 as technical (injection) replicates. This is not documented anywhere I could read; the codes could be dates/batches and the suffix could be the biological replicate.
- Cleavage agent Trypsin: the protocol only says "proteolysed"; the ms-proteomics template forbids not available, so trypsin was assumed.

Left not available: disease, age, sex (donor data not in the record; template allows it), E2 dose/duration (not in the record; treatment value is just the compound), cleavage-agent source, dissociation method, precursor/fragment tolerances, reduction and alkylation reagents (carbamidomethylation is stated, reagents are not). Not applicable is not used.

Conflicts: PRIDE/PX structured instrument = LTQ Orbitrap Velos (MS:1001742); the submitter's protocol text says Velos Pro. Annotated Orbitrap Velos Pro (MS:1003096, verified in OLS); raw header not checked. PRIDE disease "heart disease" (DOID:114) is not applied: cells are cultured MSC and the contrast is E2 treatment. Organism part umbilical cord (UBERON:0002331) is the tissue of origin (no UBERON term for Wharton's jelly); cell type mesenchymal stem cell CL:0000134. Cell lines template not declared (primary cells).

Treatment control wording "vehicle/untreated control" is a hedge because the control type is unstated.

## Review status
pending
