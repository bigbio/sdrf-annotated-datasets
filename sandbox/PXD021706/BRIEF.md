# PXD021706 SDRF annotation report

## Study
Wheat (Triticum aestivum, NCBITaxon:4565 per the PX record) mature-grain proteome of three Australian cultivars (EGA Bonnie Rock, EGA Gregory, Yitpi) and their near-isogenic lines carrying the introgressed HMW glutenin 1Ay21*. Cao H, Duncan O, Islam S, Zhang J, Ma W, Millar AH. "Increased Wheat Protein Content via Introgression of an HMW Glutenin Selectively Reshapes the Grain Proteome", Mol Cell Proteomics 2021;20:100097, PMID 34000434, PMCID PMC8214148, DOI 10.1016/j.mcpro.2021.100097. Europe PMC tags PXD021706 as an accession in this paper, and the PX record links the same PMID. Methods were read from the PMC full text (Europe PMC fullTextXML). Supplemental Table S1 (MaxQuant parameters) was not accessible.

## Scope, evidence and decisions
Status: sandbox. 35 rows x 29 columns, templates ms-proteomics + plants (v1.1.0), label-free, one row per deposited run.

- Deposited vs annotated: PRIDE FTP lists 35 `*.mzML` (typed RAW in README.txt), 35 `*.pep.xml` (SEARCH), README.txt and checksum.txt. All 35 mzML runs are annotated. No vendor Agilent .d files are deposited. The paper says 36 samples (9 lines x 4 replicates) were collected; Bonnie_Line2-R2 is absent from the deposit, so 35 rows. The file list comes from the FTP index and README, not cached counts.
- Design (stated): 3 cultivars x (parent + 2 Ay-introgressed lines) x 4 biological replicates, each replicate 20 randomly selected mature grains; BC4F4 NILs grown in 2017 at South Perth, WA. One run per biological replicate, so source name = run name (e.g. Bonnie_Line1-R1), biological replicate = R number, technical replicate 1, fraction 1.
- Organism part: caryopsis fruit (PO:0030104, verified in OLS; its definition lists wheat as an example). The sample is whole ground mature grain.
- Instrument: 6550 iFunnel Q-TOF LC/MS (MS:1002783, verified in OLS). The paper says "Agilent 6550 Q-TOF MS" and the PX record gives the same term. No raw header could be read because only mzML is deposited.
- Acquisition: data-dependent (stated), scan range 300-1750 m/z (stated), eight MS and four MS/MS spectra per second.
- Digestion: DTT reduction, iodoacetamide alkylation, trypsin 1:50 overnight (all stated). Reduction/alkylation reagents are therefore filled.
- Precursor tolerance: 20 ppm (stated, MaxQuant). Search: MaxQuant 1.6.1.0 against IWGSC wheat proteins, 1% FDR.
- Factor value[genotype] distinguishes parent from the two introgressed lines; the cultivar is in `strain or breed`.

## Not available / not applicable
- Developmental stage: not available. Grain was harvested at full maturity, but no matching EFO stage term was found in OLS.
- Fragment mass tolerance, dissociation method: not available (not stated in the readable text; the instrument settings are cited to Duncan et al.).
- Disease: not applicable (healthy plants).
- Fractionation: none stated; fraction identifier 1.

## Stated vs INFERRED
- Stated: species, cultivars, replicate count, grain tissue, DTT/IAA/trypsin, instrument, DDA, scan range, 20 ppm.
- INFERRED: Oxidation (M) as a variable modification. The paper does not list the search modifications and the PX record says "No PTMs are included". MaxQuant's default was assumed. I could not read the deposited search settings, because the 55-70 MB pep.xml files did not load in the cloud browser. This is the main open point.
- INFERRED: Carbamidomethyl (C) fixed is taken from the stated iodoacetamide step, not from a deposited search file.
- INFERRED: "Line1"/"Line2" are the two Ay-integrated lines per cultivar, from the file names plus the Methods sentence "parental cultivar and its two corresponding Ay-integrated lines". The paper does not name them individually.

## Conflicts
- The paper says 36 MS runs were collected; the deposit holds 35 (Bonnie_Line2-R2 missing).
- `comment[data file]` holds .mzML because no vendor raw is deposited. The review gate prints [OK] with an advisory (35 peak_list_data_file). The repo rule normally excludes peak lists, but mzML is the only primary-data type PRIDE labels RAW here.
- The PX record gives the instrument as "6550 iFunnel Q-TOF LC/MS", matching the paper.

## Validation
`parse_sdrf validate-sdrf --use_ols_cache_only` passes for ms-proteomics and for plants (structural only, OLS dependencies not installed). Accessions were checked by hand in OLS (PO:0030104, MS:1002783). `sdrf_review.py` prints [OK] with the advisory above.

## Review status
pending
