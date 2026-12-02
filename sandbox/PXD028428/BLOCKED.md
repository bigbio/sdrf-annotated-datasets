# PXD028428 annotation blocked

PXD028428 (ccRCC tumour vs normal adjacent tissue phosphoproteomics, Koc University; Senturk et al., Mol Cell Proteomics 2022, PMID 36152754, PMC9637947, doi 10.1016/j.mcpro.2022.100417) is a duplex dimethyl (light/heavy) study on a Q Exactive HF (PX record). It has 13 patients (P2-P14), tumour and NAT mixed 1:1 per patient, SCX into 10 fractions pooled into 6 (F1, F2, F3, F4, F58, F67 style names), TiO2-MOAC phospho-enrichment, each analysed in triplicate (rep1-rep3 = technical replicates). Deposit: roughly 250 `AS_<date>_P<n>_phospho_F<..>_rep<n>.raw` files plus 39 `AS_KidneyTissue_P<n>_phospho_rep<n>_MudPIT.msf` and `checksum.txt`.

The tumour/NAT -> dimethyl light/heavy assignment per patient is not available to us:
- **Paper (PMC9637947 full text, via Europe PMC XML):** states labelling was swapped for half of the patients to avoid label bias, and refers the per-patient layout to "supplemental File S1" (also the randomised preparation order). The Methods give no patient -> label list.
- **Supplementary file:** the Europe PMC `supplementaryFiles` endpoint triggers a download (not taken, no permission); pmc.ncbi.nlm.nih.gov showed a reCAPTCHA page (not bypassed).
- **PRIDE deposit:** the PX record lists only raw, per-patient `.msf` (multi-GB, not readable here) and `checksum.txt`; no sample sheet. PD defaults cannot give the swap.
- A guessed tumour=heavy for all rows would be wrong for about half the patients.
- Also unresolved: raw names mix fraction codes (F1F2, F5F7, F58, F67, F9T, F9FT, FT, desalted_ variants) that must be mapped to the 6 pooled fractions from the same File S1 / methods; the dated names and the paper's P-number ordering were not cross-checked.

**Evidence checked:** ProteomeCentral PROXI full record (file list and metadata, all 77k characters), PMC ID conversion, Europe PMC fullTextXML (design, labelling and fractionation sections). The PRIDE FTP folder, the `.msf` headers and the dataset's other linked paper (Mol Cancer Res 2021, PMID 33975903, global proteome of the same samples) were not read.

**To unblock:** supplemental File S1 of PMC9637947 (patient -> light/heavy swap table), or the `.msf` StudyDefinition/quantification-channel XML read by HTTP range, or the authors' layout.
