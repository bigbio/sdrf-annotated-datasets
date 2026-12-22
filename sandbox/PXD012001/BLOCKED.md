# PXD012001 annotation blocked

PXD012001 (EMT in HMLE vs HMLE-Twist-ER cells, Sanal et al., Mol Cell Proteomics 2019, PMC6731077, doi 10.1074/mcp.RA119.001446) is a duplex dimethyl study (light = epithelial HMLE, heavy = mesenchymal HMLE-Twist, per the paper) on a Q Exactive, with 40 SCX fractions per set and TiO2 / Ti4+-IMAC phospho-enriched SCX pools. The PX record still lists the publication as "pending"; the paper does cite PXD012001.

The run to sample and run to channel map is not available:
- **Label swap:** the paper states BR2 was prepared with swapped labels (light/heavy reversed), so each raw file's two channels (light, heavy) map to epithelial/mesenchymal in opposite order depending on the biological replicate.
- **Run to replicate key:** the paper gives no dates, no file names and no statement of which run set is BR1, BR2, TR1 or TR2, nor which sets are proteome vs TiO2 vs Ti4+-IMAC phospho. The deposit has about 280 RAW files in undocumented groups (`AP_20140214/20140304_HMLE_SCX_F*`, `AP_20140416_HMLE_SCX_F*_rep02`, `OK_20141119_HMLE_SCX_biorep_F*`, `OK_20150313_HMLE_SCX_biorep_F*`, `AP_20140416_HMLE_SCX_pool_TiO2_F*` (+`_rep02`), `OK_20150320_HMLE_SCX_biorep_TiO2_F*` (+`_2`), `AP_20140619_HMLE_SCX_TiIMAC_F*_rep1-3`, `AP_20140624_..._TiIMAC_F9-11`). Assigning BR1/BR2 and the swap from file-name order would be a guess.
- **HeLa runs:** `AP_20140512_HeLa_SCX_pool_TiO2_F1-10` (+`_rep_02`) are not mentioned in the paper (HeLa never named); their sample and labelling are unknown.
- **Replicate counts conflict:** the paper describes 2 biological x 2 technical replicates, but the deposit has 3 Ti4+-IMAC replicates and several extra sets.
- **Search outputs:** the deposited `EMT_biorep1/2_peptides.xlsx` and `_proteins.xlsx` are Excel files that probably carry the file to replicate key, but they could not be read here (no network in the shell, browser cannot parse xlsx).

Search parameters are recoverable from the paper (PD 1.4 + Mascot 2.5.1, Swiss-Prot 2014_08 human, Lys-C then trypsin, 20 ppm / 0.05 Da, carbamidomethyl fixed, light/heavy dimethyl N-term and K + oxidation M + phospho STY variable, HCD NCE 25), but with no run to channel key no SDRF is emitted.

**Evidence checked:** PX PROXI record (`resultType=full`, no protocol text, instrument Q Exactive, Homo sapiens); PRIDE FTP directory listing; PMC6731077 full text (Methods, replicate structure, Data availability).

**To unblock:** the `EMT_biorep1/2` xlsx sheets (spectrum file column) or a statement from the authors mapping each raw run set to BR1/BR2, proteome vs phospho enrichment (TiO2 / Ti4+-IMAC), label orientation, and what the HeLa runs are.
