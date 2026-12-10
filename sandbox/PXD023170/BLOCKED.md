# PXD023170 annotation blocked

PXD023170 ("BONCAT in Arabidopsis cell culture LC-MS", Tivendale et al., Plant J 2021, PMID 34152049, DOI 10.1111/tpj.15376) compares homopropargylglycine (HPG) and azidohomoalanine (AHA) BONCAT labelling, with and without click enrichment, against 15N labelling and untreated cells in *Arabidopsis thaliana* cell culture. PX lists an Agilent 6550 iFunnel Q-TOF.

Why no defensible SDRF:
- **No vendor raw data deposited.** The archive holds only `*.mzML` (plus one `untreated_t8_r1_f6.mgf` next to its `.mzML`), MSF/MaxQuant result tables and `proteinGroups`/`peptides` files. There is no Agilent `.d` run, so no deposited run can go into `comment[data file]` under the campaign rule (vendor RAW only), and the instrument cannot be checked against a raw header.
- **Methods not readable.** The paper is not open access (Europe PMC: `isOpenAccess` N, `inPMC` N; the Wiley page was not retrievable). Treatment doses, time points (names suggest t8/t24), enzyme, alkylation, fractionation and search settings are therefore unstated. PX modifications (monomethyl, phospho, acetyl, hydroxyl, iodoacetamide-derivatized) are the submitter's dropdown, not search settings.
- **File names are the only sample key**, and they are irregular (enriched AHA/HPG runs have no fraction index; 15N, AHA/HPG unenriched and untreated have f1-f12; `untreated_t8` only up to t8; a `.mgf` duplicate). Mapping them to treatments would rest on inference.
- No SDRF, sample sheet or study-design file is deposited (`sdrf_metadata` null).

**Evidence checked:** ProteomeCentral PROXI full record for PXD023170 (complete file list, species, instrument, publication); Europe PMC search for PMID 34152049; Wiley full text (failed). The PRIDE FTP folder and PRIDE v3 API were not opened (browser limited).

**To unblock:** the Methods and any supplementary sample table (or open-access full text), and the original Agilent `.d` runs or the authors' confirmation that mzML are the only deposited run-level files. With those, a label-free/15N/BONCAT file-name based SDRF (about 130 mzML runs) could be written.
