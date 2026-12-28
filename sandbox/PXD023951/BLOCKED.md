# PXD023951: blocked

Reason: no-channel-map. 23 TMT6plex runs outside the IgM-yeast experiment have no channel-to-sample information: IgM_TMT6 files 1-6 and 14-27, and DG75_TMT6 files 150-152. It is not stated whether each carries one TMT6 reagent (and which) or a pool.
Unblock: the paper's main-text Methods or legends, or a statement from the submitter, naming the TMT6 reagent(s) and sample in these runs; alternatively a reporter-ion check of the raw files with prideQC.

## Established so far (usable once unblocked)

| files | material | label | runs |
|---|---|---|---|
| 7-12, 28-41, 84-125 | human IgM (Sigma, from serum), trypsin | label free | 62 |
| 42-83 | human IgM | TMTzero | 42 |
| 126-149 | DG75 (DSMZ ACC 83), ZIC-HILIC glycopeptides | TMTzero | 24 |
| 153-178 | IgM : yeast interference model, MS2 and MS3 | TMT6plex, 126-131; IgM 10:4:1:1:4:10, S. cerevisiae in 126-128 | 26 |
| 1-6, 14-27 | human IgM | TMT6plex, channels unknown | 20 |
| 150-152 | DG75 | TMT6plex, channels unknown | 3 |
| 179-190 | synthetic (glyco)peptides, MS1 CV scan by direct injection | none | 12 |

The groups sum to 189 raw files. FAIMS CVs per run are in deposited file 199.
TMTzero is read from the modification name "TMT" (not "TMT6plex") in result files 194 and 195 and the PRIDE protocol.

## Raw header reads (bounded ranges; 6 files)

- Files 1, 14, 42, 126: Orbitrap Exploris 480.
- File 150: instrument string Orbitrap Lumos.
- File 159: Orbitrap Fusion.
PRIDE lists only Orbitrap Fusion Lumos, so instrument must be set per run.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD023951
- Supporting Information: https://ndownloader.figshare.com/files/28434804
- Deposited workbooks 191, 194, 195, 197, 199 under https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/05/PXD023951/
- One page of spectra PDF 192: raster images, reporter ions not resolvable.
- Main text not read: ACS (HTTP 403), bioRxiv (HTTP 429), Goettingen repository (HTTP 403), Frankfurt repository (HTTP 502), MPG.PuRe (file restricted). Article: https://doi.org/10.1021/acs.analchem.1c00802 ; preprint: https://doi.org/10.1101/2021.03.23.436434
- No SDRF was built.
