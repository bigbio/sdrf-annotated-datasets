# PXD018211: blocked

Reason: replicates-unknown. Raw headers number the digests Pr. 1-8 and 11-16 (plus 3a, 4a, 7a, 8a). No accessible source says which numbers come from independent mitochondrial isolations and which are differently processed portions of the same one, so source names and biological replicates cannot be assigned.

Unblock: Read the Experimental procedures and supplementary tables of doi:10.1111/tpj.14773, or ask the submitter, for the number of mitochondrial isolations per species, the isolation behind each Pr. number, and what the 'a' runs are.

## Checked
- PRIDE record and file list (28 Waters .raw.zip, 5 mzid): https://www.ebi.ac.uk/pride/archive/projects/PXD018211
- Sample description in all 28 raw headers: PXD018211.run_map.tsv
- Search modifications in the five mzid files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/04/PXD018211/
- First author's dissertation (methods 3.1.9, 3.2.17, 3.2.24; results 4.4): https://rosdok.uni-rostock.de/file/rosdok_disshab_0000002467/rosdok_derivate_0000099423/Wittmiss_Dissertation_2021.pdf
  Figure 42 gives n=6 without saying what was replicated.
- Europe PMC (abstract only, no open full text): https://europepmc.org/article/MED/32311173
- Publisher page (403 bot check): https://doi.org/10.1111/tpj.14773
- Preprint (429 rate limit; worth a retry): https://doi.org/10.1101/2020.03.16.993188

## Notes for a later annotation
- Organisms: Arabidopsis thaliana Col-0 and Pisum sativum cv. Kleine Rheinlaenderin, leaf mitochondrial matrix proteins, trypsin, LC-MSE on a Synapt G2-S.
- Two spike-in designs with different searches: 15N QconCAT (12 runs) and SpikeTides 13C15N-Lys peptides (16 runs, including 4 runs with no heavy peptides).
