# PXD041991: blocked

Reason: the TMT channel-to-stage map cannot be established from public evidence (no-channel-map); the BR5 files also show only four loaded reporters for five stages.
Unblock: the submitter states the reporter-to-developmental-stage assignment for the BR1, BR2 and BR5 sets, explains the four-reporter pattern of BR5, and says which sets are the three replicates of Table S1.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD041991 (63 RAW, 63 mzML, 63 mzid, one FASTA; no design or sample sheet). The mzid files give TMT6plex modifications, not the channel assignment.
- Paper, PMC10475516: five stages labelled and combined; no channel table.
- Table S1 (https://ars.els-cdn.com/content/image/1-s2.0-S258900422301742X-mmc1.xlsx): abundances per stage for three replicates, no reporter names and no run names.
- Table S2 (mmc2.xlsx): gene lists only.
- Data and code availability: PXD041991 and BioProject PRJNA967984; no code or design repository was found in the paper.

## Reporter analysis (own reading of the deposited mzML, not a statement of the authors)

MS3 reporter intensities of identified spectra were summed per protein, normalised per channel, and compared with Table S1 over every ordered choice of five of the six reporters.

| file set (Fxn4 T1) | reporters with signal | best order for stages 34,40,42,45,47 | r (next best) |
|---|---|---|---|
| BR1 | 126-130 | 126,127,128,129,130 (Table S1 replicate 1) | 0.73 (0.68) |
| BR2 | 126-130 | 126,127,130,128,129 (Table S1 replicate 2) | 0.50 (0.48) |
| BR5 | 127,128,130,131 | none usable | - |

BR5 Fxn1 T1 shows the same four reporters as BR5 Fxn4 T1. The BR1 order is an inference; it is not carried over to BR2 or BR5.

## Facts established for a later annotation

- 63 RAW files: replicates BR1, BR2, BR5 in file names, fractions Fxn1-Fxn7, injections T1-T3. Irregular: BR2 Fxn6 has T1, T3, T4; BR5 Fxn3 has AB10_T1, AB10_T2, AB11_T2.
- Organism Xenopus laevis; whole otic vesicles, 5 pooled per stage and replicate (paper).
- Stage list: 34, 40, 42, 45, 47 (PRIDE, Methods, Table S1); the paper's Animals section says 43 instead of 42.
- Instrument: the headers of all 63 mzML files say Orbitrap Fusion (MS:1002416); PRIDE and the paper say Orbitrap Fusion Lumos. Follow the headers.
- Precursor tolerance: observed mass errors in three mzid files extend to about 10 ppm, so the paper's 4.5 ppm does not match the search.
- Search (mzid): Trypsin, 2 missed cleavages; TMT6plex on K and peptide N-terminus and carbamidomethyl C behave as fixed; methionine oxidation and some N-terminal acetylation occur.
