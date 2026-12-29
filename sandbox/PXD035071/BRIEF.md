# PXD035071 SDRF annotation report

## Study
Structural proteome (SDS-PAGE gel-band proteomics) of purified virions of the kiwifruit-pathogen phage PhiPsa374 (Otago, Dunedin). "A lipopolysaccharide-dependent phage infects a pseudomonad phytopathogen and can evolve to evade phage resistance", Warring et al., Environ Microbiol 2022, DOI 10.1111/1462-2920.16106, PMID 35912527, PMC9796965. Deposited to PRIDE 2025-08 by T. Kleffmann (Otago), lab head P. Fineran.

## Scope, evidence and decisions
Status: sandbox. 16 rows (2 replicates R1/R2 x 8 gel fractions F1-F8), label free, one row per raw file.

- Deposited-vs-annotated: PRIDE FTP /2025/08/PXD035071/ lists 16 RAW (14142_Exp2_R{1,2}_F{1..8}.RAW) plus PsaM .msf/.mzML/.pep.xml/.prot.xml/checksum.txt. PROXI datasetFiles agrees. All 16 RAW annotated; none excluded.
- Stated (paper Methods): purified virions (CsCl gradient) boiled in SDS dye, 12% SDS-PAGE, lane cut into eight molecular-weight fractions, in-gel trypsin digestion, Ultimate 3000 nanoLC to LTQ-Orbitrap XL, Proteome Discoverer with Sequest HT/Mascot/MS Amanda, Percolator q<0.01. So: Trypsin, SDS-PAGE fractionation, F1-F8 = the eight fractions, LTQ Orbitrap XL (PX record says generic "LTQ Orbitrap"; paper is more specific and used).
- Organism: Otagovirus Psa374 NCBITaxon:2560680 (live OLS, synonym "Pseudomonas virus Psa374"). PX record lists "Pseudomonas phage PaMx74" taxid 1175663 (not used; conflict noted). Organism column holds the label only, as in other bacterial SDRFs of this campaign.
- organism part, cell type, disease: not applicable (virion preparation).
- Fixed/variable modifications (Carbamidomethyl C fixed, Oxidation M variable, Deamidated N,Q variable): INFERRED. Paper states none; PX record lists MOD:00397 iodoacetamide derivatised, MOD:00400 deamidated, MOD:00425 monohydroxylated residue, which I mapped to UNIMOD 4, 7, 35. The deposited 2.2 GB .msf (PD) holds the real settings but could not be read from the cloud browser; static vs dynamic and residues are therefore unverified.
- Left not available: dissociation method, collision energy, precursor and fragment tolerance (not stated in paper; would be in .msf/raw headers), reduction and alkylation reagents (paper silent; the carbamidomethyl row follows the PX modification list, so reagent kept not available, not not applicable).

## Stated vs INFERRED
- INFERRED: R1/R2 meaning. File names carry no description; paper mentions a single "gel lane". Treated as two replicates (biological replicate 1/2, technical replicate 1); could be two lanes of the same prep (technical). Source names PsaPhi374_virions_R1/R2 are mine.
- INFERRED: the three modifications above (see above).
- INFERRED: "Exp2" and "PsaM" in file names are submitter labels with no documented meaning.

## Conflicts / caveats
- The paper full text (PMC9796965) does not mention PXD035071 or ProteomeXchange (searched the page; only BioProjects PRJNA236447/PRJNA853093 appear). The link rests on the PX record's publication field plus same lab and methods; plausible, not verified from the paper.
- Instrument not verified from RAW headers (250-450 MB files; cloud browser only).
- Validation: parse_sdrf validate-sdrf --template ms-proteomics --use_ols_cache_only passes (OLS dependencies absent, so structural only); sdrf_review.py prints [OK] (advisory: no factor value; the design has no varied condition). Template declared on all rows: ms-proteomics only (no organism template fits a phage; same approach as PXD004888).

## Review status
pending
