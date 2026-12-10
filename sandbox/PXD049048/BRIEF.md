# PXD049048 SDRF annotation report

## Study
In vitro Chk1 phosphorylation-site mapping on recombinant Drosophila melanogaster CMG helicase (18O-ATP). Koit S et al., "A conserved phosphorylation mechanism for regulating the interaction between the CMG replicative helicase and its forked DNA substrate", J Biol Chem 2025, PMID 40090586, PMC12018195, DOI 10.1016/j.jbc.2025.108408 (CC BY). The paper's Data availability statement cites PXD049048 and PXD049049 (verified), so the PX link is correct. PXD049048 = Drosophila CMG (PX species 7227); PXD049049 is presumably the mouse MCM2-7 arm (not checked).

## Scope, evidence and decisions
sandbox: 2 rows x 32 cols (Dm1.raw, Dm2.raw), templates ms-proteomics v1.1.0 + invertebrates v1.1.0. Validates with parse_sdrf for each template (structural only: OLS deps absent) and sdrf_review.py prints [OK].

Deposited vs annotated: PROXI record lists exactly 2 raw files (Dm1.raw, Dm2.raw); both annotated. Other deposited files: 8 APL peak lists (allSpectra.HCD.FTMS.secpep.sil0_0..7.apl), mqpar.xml, mzTab.mzTab.gz, FASTA (Dmel_Chk1_CMG_uniprotKB_2023_09_25.fasta), checksum.txt. The PRIDE FTP, file viewer and v3 API could not be read (FTP: upstream connection failure; viewer: "only files hosted on public archive"), so the list comes from the ProteomeCentral PROXI record only and mqpar.xml was NOT read.

Stated (paper Methods): kinase reactions with 1 mM [18O]ATP, no insulin; LysC + trypsin digestion; two LC-MS/MS analyses: first LTQ Orbitrap XL (Agilent 1200 nanoLC, 120 min, MS 300-1800 m/z, R 60000, top 5), second Q Exactive Plus (Ultimate 3000, 90 min, MS 350-1400, R 70000, top 10); MaxQuant 2.2.0.0, Phospho (STY) and manually added phospho 18O (STY) variable, default parameters otherwise; DDA implied by top-N.

INFERRED / unresolved:
- Dm1 -> LTQ Orbitrap XL and Dm2 -> Q Exactive Plus is INFERRED from file order vs "first/second analysis". Raw headers were not readable. PX instruments (Q Exactive; LTQ Orbitrap) are consistent with both instruments being present but give no file mapping. This is the open point.
- The paper says both mouse MCM2-7 and Drosophila CMG were mapped in the two analyses; which analysis(es) the Drosophila files belong to is unstated.
- Modification: only Phospho (UNIMOD:21, STY, variable) recorded. The "phospho 18O (STY)" custom variable mod has no UNIMOD accession and was not written; mqpar.xml should give its definition.

Not available / not applicable: organism part, disease, cell type, material type, developmental stage, strain are `not applicable` (purified recombinant proteins, no organism-derived sample; expression host not looked up). Dissociation method, collision energy, tolerances (mqpar defaults not read), reduction/alkylation reagents (unstated, and no carbamidomethyl read from the search) are `not available`. MS1 scan ranges from the Methods. Label = label free sample (18O is on the phosphate, a reaction label, not a peptide label channel). Source names are distinct per file (separate experiments), biological replicate 1 each.

Factor value: instrument (the only contrast between the two runs; not a biological factor).

## Review status
pending
