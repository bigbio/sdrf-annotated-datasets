# PXD020922 - BLOCKED

Reason: replicates-unknown. Run names and the Skyline documents label runs rep1-rep3, but no source read states whether these are biological replicates or repeat preparations/injections. Source names and replicate numbers therefore cannot be assigned. The paper that may state it (Li et al. 2022, Nature, doi:10.1038/s41586-022-05508-0) is closed access and could not be read.

Unblock: a submitter statement, or the paper's Methods / figure legends / Reporting Summary, saying what rep1-rep3 are in each experiment. With that, the dataset looks annotatable (103 raw files, all mapped to a Skyline replicate name).

## Checked
- PRIDE project record and file list (103 raw files, 8 Skyline zip archives).
- All 8 Skyline documents: raw file to replicate name, peptides, modifications, settings. No notes or replicate annotations. Extracted map: run_map.tsv.
- Europe PMC (abstract only, no supplement), OpenAlex (closed), publisher article and supplement URL (HTTP 503), Europe PMC preprint search (no preprint of the study seen).
- Related records PXD020864, PXD020874, PXD037257 (no replicate statement for these runs).

## Notes for whoever resumes
- Only 53 of the 103 file names in the Skyline documents match deposited names exactly; the other 50 were renamed (e.g. "leyding"/"ledig" -> "interstitialcells", "skt muscle" -> "sktmuscle", "sepermatid_ko_rep1" -> "sepermatid_ko_diff_protein_rep1"). The deposited-name pairing for these should be confirmed from raw-header acquisition times.
- Cell-type abbreviations (spg, pac, rs, es) are not expanded in this record; PXD020874 (same paper's authors and study) names the germ-cell stages.
- Skyline settings: trypsin, no missed cleavages, Carbamidomethyl (C), heavy C-terminal K (13C6 15N2) and R (13C6 15N4) standards; instrument per PRIDE is Orbitrap Fusion Lumos. Fragment tolerance differs between documents (0.055 or 0.6 m/z).
- BSA runs are negative controls; dilution-series runs (0.5-4 units) are linearity tests.
