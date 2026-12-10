# PXD018781 SDRF annotation report

## Study
Divergent features of the coenzyme Q:cytochrome c oxidoreductase complex in Toxoplasma gondii parasites (Hayward et al., PLoS Pathog 2021, doi 10.1371/journal.ppat.1009211, PMC7877769; the paper's Data Availability cites PXD018781). Anti-HA immunoprecipitation of TgMPPa-TEV-HA (bait) vs TgCox2a-TEV-HA (unrelated Complex IV control), 3 independent experiments each, tachyzoites grown in HFF.

## Scope, evidence and decisions
Status: sandbox. 12 rows = 12 deposited RAW (FTP listing re-derived: 2 lines x 3 replicates x {SENS, pAGC}); the 12 .mgf, peptides_1_1_0.mzid.gz and generated/ files are not listed as data files. Every RAW has a sample, none excluded.
Template: ms-proteomics only (no protist organism template exists; sample-metadata columns inherited). Validated with parse_sdrf (ontology validation unavailable offline, structural pass) and sdrf_review.py [OK].
- Organism: Toxoplasma gondii, NCBITaxon:5811 (verified in OLS). PX record lists strain GAB3-2007-GAL-DOM9 (taxid 1204162); the paper uses TATi-delta-ku80 parental line (RH-derived), so the PX species field was not used. Strain column is not licensed by ms-proteomics, so strain is not recorded.
- Instrument Q Exactive HF (MS:1002523): PX record and paper agree; raw headers NOT read (no network range-read here).
- DDA, HCD NCE 28%, MS1 350-1500 at 60k, 10 ppm / 0.02 Da, trypsin, fixed Carbamidomethyl C: from paper Methods (PEAKS Studio 10.5 vs ToxoDB). Paper states semi-specific trypsin, 1 missed cleavage; no variable modifications stated.
- Source name = line_rep (6 sources); biological replicate 1-3 = the three independent experiments (stated). Factor value[treatment] = which line was immunoprecipitated (bait vs control).

## Values left not available / not applicable
- reduction reagent, alkylation reagent: not available (paper says "reduction and alkylation", reagents unnamed; Carbamidomethyl fixed implies alkylation).
- organism part, cell type, disease: not applicable (cultured parasite tachyzoites in HFF; tachyzoite is a life stage, not a CL cell type). Material type: cell.
- Not recorded: fractionation (none stated), LC gradient/column (only "as previously described").

## INFERRED vs stated
- INFERRED: SENS and pAGC suffixes. Not defined in paper or PX record. Treated as two runs of the same IP sample (technical replicate 1 = SENS, 2 = pAGC), probably two instrument methods (sensitivity / predictive AGC). If they are in fact different samples, the mapping changes.
- INFERRED: label free (no label stated).
- Modifications taken from the paper, NOT from the deposited search output: peptides_1_1_0.mzid.gz could not be opened in the cloud browser.

## Conflicts
PX species strain vs paper parental line (above). PX modifications also list MOD:00397 (iodoacetamide derivatized residue), consistent with IAA, but the reagent is not stated in the paper, so left not available.

## Review status
pending
