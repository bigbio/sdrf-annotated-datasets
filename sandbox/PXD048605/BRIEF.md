# PXD048605 SDRF annotation report

## Study
Comparative proteomics of hemolymph and salivary glands of Rhodnius prolixus and R. colombiensis (lytic activity against Trypanosoma cruzi). Paper: PLoS Negl Trop Dis, DOI 10.1371/journal.pntd.0011452 (full text read via journals.plos.org; it names PXD048605 in the data statement). Templates: ms-proteomics + invertebrates (v1.1.0).

## Scope, evidence and decisions
sandbox, 12 rows (12 deposited raw-run zips x 1 label-free channel). Deposited files (PRIDE FTP listing, re-derived): 12 sample zips plus 12 `Ingel*_MGFPeaklist_*.zip` search peak lists. Only the 12 sample zips are annotated; MGF peak lists are not raw data (matching F-numbers are the search-side IDs of the same runs, mapping not stated).
Groups (4 x 3, taken from file names; paper says three replicates): R. prolixus hemolymph (23622_1, 24331, 24332), R. colombiensis hemolymph (23624_3, 24335, 24336), R. prolixus gland (23627_6, 24341, 24342), R. colombiensis gland (23629_8, 24343, 24345).
Methods (stated): fifth-instar nymphs, 8 days post-feeding; cell-free hemolymph; salivary glands (20 pairs); urea/thiourea/CHAPS lysis, SDS-PAGE as storage matrix, in-gel DTT/iodoacetamide/trypsin; nanoLC 64 min, DDA top 20; Mascot 2.5.1, 0.1 Da peptide and fragment tolerance, carbamidomethyl C fixed, Met oxidation and N/Q deamidation variable; Scaffold 4.8.3.
Organs: file names say "gland_epithelium", the paper says salivary glands; annotated as saliva-secreting gland (UBERON:0001044, the label OLS returns for "salivary gland").

## Left not available / not applicable
- developmental stage: not available (paper states fifth-instar nymph; no stage-specific term found in OLS, only generic BTO nymph).
- strain or breed: not available (not stated).
- disease: not applicable (uninfected vector tissue; infection status not stated, treated as inferred).
- dissociation method, collision energy, ms1 scan range, fractionation: columns omitted (not stated; whole lane, single fraction assumed, fraction = 1).

## Stated vs INFERRED / conflicts
- INSTRUMENT CONFLICT: PX record says 4700 Proteomics Analyzer (MALDI); paper says AB SCIEX 5600 LC-MS/MS. Used TripleTOF 5600 (MS:1000932); exact model (5600 vs 5600+) is inferred. Raw contents were not inspected (zips not opened, no network from shell).
- comment[data file] is the deposited zip name, not an inner vendor file (inner .wiff names unverified).
- Biological replicate numbers 1-3 are assigned by file order (INFERRED).
- Which gel bands/lane were digested is not stated; one run per sample assumed.
- Carbamidomethyl/oxidation/deamidation from Methods text; no search parameter file deposited (Mascot output not deposited).

## Review status
pending
