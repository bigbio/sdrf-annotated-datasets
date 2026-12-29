# PXD000013 (iQuARI): blocked

**Reason:** No readable source states what was labelled with each iTRAQ 4plex channel (114, 115, 116, 117). The deposit and the paper's supplement do not give the channel-to-sample map, and the article's main text could not be read. Reporter ions in the deposited spectra occur in all four channels for both human and Pyrococcus furiosus identifications, so the map cannot be read from the data either.

**Unblock:** The submitters (or a reader with access to the article, doi 10.1021/pr300247u) provide, for each experiment (1, 2, 3a, 3b, 3c), the organism, preparation and amount labelled with each of the channels 114 to 117, and whether the two 3a/3b/3c runs are re-injections and the platelet material of experiments 2 and 3 is the same.

## What was established

PRIDE experiments (human and P. furiosus search of the same spectra) and raw files. The method names, sample names and isolation widths come from the raw file headers (first 4 MB of each file); experiment numbers from supplementary table 1.

| Supplement experiment | PRIDE experiments (human / pfu) | Raw files | Sample name in raw header | Gradient, isolation width |
|---|---|---|---|---|
| 1 (HeLa) | 27082 / 27083 | Velos02_02798.raw | iQuari HelavsPfu iTRAQ 1 ug | 185 min, 2 m/z |
| 2 (platelet) | 27084 / 27085 | velos004195.raw | MV QC_iTRAQ pfu plt multiplexing1 ug TEST | 180 min, 3 m/z |
| 3a (platelet) | 27094, 27095 / 27096, 27097 | VELOS02_01178.raw, VELOS02_01180.raw | iS-Pfu-low complexity 4von80 1.5h | 95 min, 2 m/z |
| 3b (platelet) | 27090, 27091 / 27092, 27093 | VELOS02_01177.raw, VELOS02_01179.raw | iS-Pfu-low complexity 4von80 3h | 185 min, 2 m/z |
| 3c (platelet) | 27086, 27087 / 27088, 27089 | VELOS02_01182.raw, VELOS02_01184.raw | iTRAQ si isolation 1m/z 3h | 185 min, 1 m/z |

The assignment of experiment to raw file is inferred from sample names and method settings. Which raw file of a pair is "replicate 1" was not established.

Deposited search settings (PRIDE XML and mzTab of the experiments): 10 ppm precursor, 0.02 Da fragment, 2 missed cleavages (read from 27082), OMSSA score reported through PeptideShaker; variable modifications iTRAQ4plex on K, N-terminus and Y, carbamidomethyl on the N-terminus, hydroxylation on K. Instrument: LTQ Orbitrap Velos (raw headers; PRIDE says LTQ Orbitrap).

## Reporter signal check

Summed reporter intensity (114/115/116/117) of the identified spectra in the deposited mgf and mzTab files, m/z window 0.005:

| PRIDE experiment | Species searched | Share of summed intensity |
|---|---|---|
| 27082 | human | 0.24 / 0.24 / 0.27 / 0.25 |
| 27083 | pfu | 0.27 / 0.27 / 0.24 / 0.22 |
| 27084 | human | 0.12 / 0.14 / 0.37 / 0.38 |
| 27085 | pfu | 0.10 / 0.12 / 0.39 / 0.40 |
| 27090 | human | 0.14 / 0.24 / 0.33 / 0.30 |
| 27092 | pfu | 0.11 / 0.18 / 0.31 / 0.41 |

Supplementary figure 2 shows two human and two pfu intensity distributions, but does not say which channels they are.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD000013 (protocols "Not available"; 8 raw files, 16 PRIDE XML, mgf and mzTab files; no design file)
- PRIDE XML headers of the experiments and mzTab metadata: https://ftp.pride.ebi.ac.uk/pride/data/archive/2012/08/PXD000013/ (sample names "HeLa", "Human platelets", "pfu"; no channel information)
- Europe PMC: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22874012%20AND%20SRC:MED (abstract only, not in PMC)
- Supplement: https://ndownloader.figshare.com/files/4123636 (supplementary figures and table 1; no channel map)
- ACS: https://pubs.acs.org/doi/suppl/10.1021/pr300247u (HTTP 403)
- Repository copies listed for the article: https://biblio.ugent.be/publication/3055333/file/3184661 (sign-in required), https://zenodo.org/record/3425392 (HTTP 410, removed on request); neither was pursued further
- Searches of Zenodo, GitHub and the web for iQuARI: no code or design deposit found
