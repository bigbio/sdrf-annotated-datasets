# PXD020584 SDRF annotation report

## Study
Formation of a protein corona on the surface of extracellular vesicles in blood plasma (Toth EA et al., J Extracell Vesicles 2021;10(11):e12140; PMID 34520123, PMC8439280, DOI 10.1002/jev2.12140). Europe PMC text-mining lists PXD among the accessions of this paper, and the PX record links the same PMID/DOI.

## Scope, evidence and decisions
sandbox: 64 rows x 33 cols, label-free DDA, one row per deposited .baf file (templates ms-proteomics + human).

Deposited vs annotated: the file list was taken from the ProteomeCentral PROXI record (MS:1002846 "Associated raw file URI" entries, 64 distinct .baf; list in scratch/PXD020584/baf_list.txt). The PRIDE FTP folder (2022/02/PXD020584) timed out in the cloud browser, so the list is NOT re-derived from FTP. All 64 .baf files are annotated. The PROXI record also lists .xlsx search-output files (Sample_*.xlsx); three have no matching .baf (Sample_10_HS_nascent_UC, Sample_11_HS_nascent_UC, and the "washed_pellets" spellings for samples 4/5/6 which are the same samples as the 12.5 g .baf). Those xlsx were not opened.

Run -> sample key: the run name itself (Sample_<n>_<HS|RA>_<fraction>). HS = healthy-subject EV-depleted plasma, RA = rheumatoid arthritis patient EV-depleted plasma (paper section 2.2/Fig. 1).
- nascent_THP1 (+_SEC/_UC): THP1 medium-sized EVs incubated in HS/RA EVDP and re-isolated (dC, SEC or density-gradient UC). INFERRED reading of "nascent_THP1" (see below).
- nascent_PLT: Optiprep-purified platelet EVs, same design. INFERRED.
- washed_pellet_12.5 / _20.5 / _UC / _SEC: mock pellets of EVDP (protein aggregates) after 12,500 g or 20,000 g centrifugation, DGUC or SEC (paper results, Fig. 5).
- plasmaEV: plasma-derived mEVs.

Instrument: paper states Bruker Maxis II (nanoRSLC, CaptiveSpray), mapped to maXis II MS:1003004 (verified in OLS). PX record says "maXis" (MS:1001541); paper preferred, instrument not read from .baf headers.
Search (paper only; deposited xlsx not read): Mascot 2.5 + X!Tandem, SwissProt human 2015_08, 10 ppm / 0.15 Da, 2 missed cleavages, carbamidomethyl C fixed, deamidation N,Q and oxidation M variable. Trypsin (miniaturized tryptic digestion).
Ontology terms verified live in OLS: maXis II MS:1003004, rheumatoid arthritis MONDO:0008383, blood plasma UBERON:0001969, monocyte CL:0000576, platelet CL:0000233. UNIMOD 4/7/35 as used in other validated files in this campaign.

Validation: parse_sdrf validate-sdrf with --template ms-proteomics and --template human both pass (structural only, OLS dependencies not installed); sdrf_review.py prints [OK].

## Values left not available / not applicable
- sex, age: not available. The paper gives cohort summaries only (17 RA, 20 HS; per-subject data in supplementary Tables S4/S5, not retrieved), and the run-to-donor key is unknown.
- reduction/alkylation reagent, dissociation method: not available (not stated; carbamidomethyl was searched as fixed).
- organism part for THP1/platelet EV rows, material type, strain: not applicable.
- cell type: monocyte (THP1) / platelet for the cell-derived EV rows; not applicable for plasma-derived material.

## Stated vs INFERRED
Stated: HS/RA group, fraction type and isolation method (from run names + Methods), instrument, search settings, adult cohort (HS 25-62 y, RA 26-84 y).
INFERRED: (1) that the number n in Sample_n is a biological replicate (used as biological replicate; each run has its own source name because the run->donor/pool key is not available); (2) "nascent_THP1/PLT" with HS/RA = nascent EVs after incubation in that plasma (corona-coated EVs), not plasma-free EVs; (3) disease of plasma donors applied as characteristics/factor for the cell-derived EV rows (describes the plasma they were incubated in, not the cells).

## Conflicts
PX instrument maXis vs paper maXis II. PX modification field lists only iodoacetamide derivatized residue; paper/search lists also deamidation and oxidation.

## Review status
pending
