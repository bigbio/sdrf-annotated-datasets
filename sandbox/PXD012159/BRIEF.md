# PXD012159 SDRF annotation report

## Study
Thermotolerance of camel cells (PX title "thermotolerance of camel cells"). Paper: Saadeldin IM et al., "Thermotolerance and plasticity of camel somatic cells exposed to acute and chronic heat stress", J Adv Res 2019;22:105-118, doi:10.1016/j.jare.2019.11.009, PMC6965514, PMID 31969994. The paper cites PXD012159 (Abstract and Results), so the PX link is correct. Submitter/lab head: CCHE-57357, Cairo, Egypt.

## Scope, evidence and decisions
Status: sandbox. 5 rows (5 .wiff runs, label-free), templates ms-proteomics + vertebrates.

- File list derived from the ProteomeCentral PROXI record (fetched 2026-11-27, page URL checked): 5 .wiff (+ .wiff.scan), 5 .mzid, 5 .mgf. PRIDE FTP listing tried once: upstream connection timeout. Europe PMC REST tried: connection failure; paper read from PMC HTML.
- Deposited vs annotated: 5/5 raw runs annotated (180422-Islam-C2H-01, 180422-Islam-HS2H-01, 180426-Islam-C20H-01, 180426-Islam-HS20H-01, 180426-Islam-AR-01). mzid/mgf are processed files of the same runs (the mgf dates 180516 differ from wiff dates; names match by group code) and are not given their own rows.
- Run -> sample mapping: from file-name group codes, matched to the Fig. 3 legend (C2hrs control, HS2hrs 45 C 2 h, C20hrs control, HS20hrs heat shock, AR24hrs recovery at 38 C for 24 h). Fig. 2B places recovery in the chronic experiment, and the Abstract says recovery followed chronic exposure, so AR = 45 C 20 h then 38 C 24 h. The Fig. 3 legend is internally garbled for C20hrs/HS20hrs ("2 h"); Methods/Abstract (20 h) used.
- Sample: primary granulosa cells from camel (Camelus dromedarius, NCBITaxon:9838) ovaries (UBERON:0000992), antral follicles, abattoir in Riyadh; granulosa cell CL:0000501; sex female (ovary source); material type "cell". Culture DMEM + 10% FBS + 1 mg/mL gentamycin at 38 C, 5% CO2 (stated; no SDRF column licensed by the declared templates for medium, recorded here).
- Prep (stated): 8 M urea lysis, in-solution digestion of 30 ug, TCEP 5 mM (PRIDE:0000609), iodoacetamide 10 mM (PRIDE:0000599), trypsin 50:1 overnight. No gel and no fractionation: fraction identifier 1, fractionation method not applicable. (The SDS-PAGE term PRIDE:0000568 is therefore not used.)
- MS (stated): TripleTOF 5600+ (MS:1002584), Eksigent nanoLC 400/425, 55-min gradient, DDA top-40, charge 2-5, MS 400-1250 m/z, MS/MS 170-1500 m/z.
- Search (stated, Methods; the mzid files were not read): X!Tandem in PeptideShaker 1.16.26, Camelus UniProtKB/TrEMBL (462 entries); precursor 20 ppm, fragment 10 ppm; Carbamidomethyl C fixed (UNIMOD:4); variable Oxidation M (UNIMOD:35), Acetyl protein N-term and K (UNIMOD:1), Pyro-carbamidomethyl N-term C (UNIMOD:26).
- Accessions checked live in OLS on 2026-12-01: CL:0000501, UBERON:0000992, NCBITaxon:9838, MS:1002584, UNIMOD:26. Other terms are the standard campaign terms used in earlier validated files.

## Values left not available / not applicable
- developmental stage: not available. The animal ages are not stated (abattoir ovaries).
- strain or breed: not available. Not stated.
- fractionation method: not applicable. In-solution digest, no fractionation.
- biological replicate 1 / technical replicate 1: "Each sample was run in triplicate", but only one run (-01) per group is deposited.

## Stated vs INFERRED
- INFERRED: dissociation method HCD/beam-type CID (MS:1000422). This is the TripleTOF default, but the paper does not state it.
- INFERRED: the AR file is recovery after the chronic (20 h) shock, based on Fig. 2B and the Abstract; the file name does not say so.
- INFERRED: run-to-group mapping from the file-name codes, matched against the figure abbreviations. No sample sheet is deposited.

## Conflicts
- Instrument: PX record says TripleTOF 5600 (MS:1000932); the paper says TripleTOF 5600+. The paper was used. The .wiff headers were not read (no network), so this is unresolved.
- Triplicate injections are stated, but only one run per group is deposited.
- The PX modifications field says "No PTMs are included in the dataset"; the paper lists the search modifications, which were used.

## Review status
pending
