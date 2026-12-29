# PXD024696 annotation blocked

PXD024696 (clear cell renal cell carcinoma tumour vs normal adjacent kidney tissue, 13 patients P2-P14, Senturk et al., Mol Cancer Res 2021, PMID 33975903, DOI 10.1158/1541-7786.mcr-21-0004) is a 2-plex dimethyl (light/heavy) SCX-fractionated study (fractions F1-F9 plus FT per patient, two technical replicates rep1/rep2 with a label swap) on Q Exactive / Q Exactive HF. Deposit: PD 1.4 `.msf` plus `.raw` per fraction (PX record lists the files; FTP folder holds only `.raw` and `.msf`).

The label -> condition map is not available:
- **PRIDE protocol text:** says only that tumour and normal adjacent samples were dimethyl-labelled (light/heavy) and that "samples with labeling swap" were transformed to H/L. It does not say which of tumour/normal carries light or heavy in rep1 vs rep2 for any patient.
- **File names:** `AS_<date>_KidneyTissue_P<n>_SCX_F<k>_rep<1|2>` carry patient and replicate but not the label orientation.
- **Deposited search files:** per-fraction `.msf` (200-370 MB each, 2-plex dimethyl quantification) were not opened; PD study definitions normally carry no sample names (see PXD022257), so a map is not expected there.
- **Paper:** Mol Cancer Res, not open access, not in PMC/Europe PMC full text; aacrjournals.org blocked by a bot check (not bypassed). No supplementary table reachable.
- **Other:** no sample sheet or README in the FTP folder; no patient-level metadata (age, sex, stage) available.

Without the orientation, every row's sample identity (tumour vs normal adjacent) would be guessed on 2 channels x ~230 raw files.

**Evidence checked:** ProteomeCentral PROXI record (full); PRIDE v3 project record (sample/data protocols); PRIDE FTP directory listing (first page); Europe PMC search for the PMID and the accession (1 hit, closed access).

**To unblock:** the paper's Methods/supplement stating the label orientation per patient and replicate (or a deposited design table), plus per-patient clinical data if wanted.
