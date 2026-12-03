# PXD008665 SDRF annotation report

## Study
The impact of circulating preeclampsia-associated extracellular vesicles on the migratory activity and phenotype of THP-1 monocytic cells. Kovacs AF et al., Sci Rep 2018, 8:5426, doi 10.1038/s41598-018-23706-7, PMID 29615814, PMC5882809. The paper's Data availability statement cites PXD008665 (checked).

## Scope, evidence and decisions
sandbox, 26 rows x 31 cols, templates ms-proteomics + human (v1.1.0), one row per deposited run (label free).

Deposited-vs-annotated: the PX record lists 26 mzXML files and 26 Mascot .dat search outputs (PRIDE submission type PARTIAL). No vendor raw files (.d) were deposited, so `comment[data file]` holds the deposited mzXML names; the CI review prints only an advisory (peak_list_data_file). The PRIDE FTP directory listing timed out in the cloud browser; the file list comes from the ProteomeCentral PROXI record (datasetFiles). All 26 mzXML runs are annotated; none excluded. 14 patient/prep IDs: K004, K006, K0012, K0015, K3013, K3014, K3016 and P003, P006, P012, P013, P019, P020, P025, each as MV and EXO, except P020 and P025 (MV only, no EXO files or .dat deposited).

Technical (stated, PRIDE protocol text and paper): Bruker maXis II Q-TOF (PX record says maXis, MS:1001541 used; maXis II has no separate accession checked), Waters nanoAcquity or Dionex Ultimate 3000, in-solution trypsin digest, Mascot 2.5 / ProteinScape 3.0, SwissProt 2015_08 human, 7 ppm precursor, 0.05 Da fragment, 2 missed cleavages, carbamidomethyl fixed, deamidation (NQ) and oxidation (M) variable. DDA is inferred from shotgun proteomics plus Mascot search.

Sample: human third-trimester pregnant women, plasma EVs (12.5K pellet "microvesicles" = MV, 100K pellet "exosomes"/small EV = EXO). Organism part blood plasma (UBERON:0001969). Disease preeclampsia (MONDO:0005081) vs normal. Factor value = disease. Source name is patient ID plus fraction (each EV prep is a separate sample).

## Values left not available / not applicable
- age: not available (patient characteristics only in Suppl. Table 2, not read).
- cell type, material type: not applicable (EV preparations, not cells).
- dissociation method: not available (not stated; Q-TOF, not assumed CID).
- reduction / alkylation reagent: not available (paper lists carbamidomethyl as fixed search mod but no wet-lab reduction/alkylation step is described).
- sex: female, from "pregnant women" (stated at cohort level).

## Stated vs INFERRED
- INFERRED (material): the group code. No source maps IDs to groups. P = preeclampsia and K = control (Hungarian kontroll) is inferred from the file-name prefix only; the Sci Rep Methods and PRIDE record give no sample key (Suppl. Table 2 patient characteristics not accessible). This is the main reason for sandbox, not annotated.
- INFERRED: MV = 12.5K pellet, EXO = 100K pellet; DDA; biological replicate numbering (order within group, one patient per number).
- Paper states "minimum of 6 samples/group" and MS on both fractions for healthy (HP) and PE groups; whether MS samples were pooled is not stated (rows treated as individual patients).

## Conflicts
- PX/PRIDE instrument maXis vs paper maXis II: kept PX accession.
- PRIDE lists modification terms MOD:00425 hydroxylated residue, MOD:00397 iodoacetamide derivatized, MOD:00400 deamidated; consistent with the search params used.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` passes per template (ms-proteomics, human) but OLS ontology validation was unavailable in this environment, so accessions were verified live in OLS (maXis MS:1001541, preeclampsia MONDO:0005081, blood plasma UBERON:0001969); UNIMOD:4/7/35 and MS:1001251, PRIDE:0000627 follow existing campaign files. sdrf_review.py prints [OK] with the peak-list advisory.

## Review status
pending
