# PXD083581: BLOCKED (partial annotation)

Reason: the deposit holds two TMTpro 18-plex sets of 30 fractions each. The channel-to-sample map of the set 20220610_Req114-SB-Pawlyn_01 to _30 is not given by any source read. Its Proteome Discoverer result file has no study factors (only channels 126, 127N and 127C typed as control), and neither the paper nor its supplement lists channels.

Unblock: the submitter or corresponding author supplies the channel-to-sample table (cell line or patient sample, treatment and replicate per TMT channel) for the 20220610 set.

## Established

- The partial SDRF covers only the set 20220713_Req114-SB-Pawlyn_R2_01 to _30 (30 fractions x 18 channels = 540 rows).
- Its channel map comes from the "cell line" study factor stored in 20220713_Req114-SB-Pawlyn_R2.pdResult: 126-127C 1_CTRL_H929; 128N-129N 2_LenR_H929; 129C-130C 3_PomR_H929; 131N-132N 4_220R_H929; 132C-133C 5_CTRL_MM1S; 134N-135N 6_220_MM1S.
- "220" is read as iberdomide (CC-220); the paper names the iberdomide-resistant lines Iber-R-H929 and Iber-R-MM1s.
- The three channels of a group are taken as biological replicates: the supplement (Supplementary Figure 4 legend) states that the proteomics data are n=3 independent biological repeats. Replicate numbers 1-3 follow channel order.
- The search node lists phosphorylation (S, T, Y) as a variable modification and a 0.02 Da fragment tolerance. The paper and PRIDE text give 0.5 Da (the value of another node in the same workflow) and do not mention phosphorylation.
- The result file of the 20220610 set names its raw files Req116 where the deposit says Req114; file sizes of the deposited files match those listed in it.

## Limitations

- Which control (DMSO matched to which drug) the CTRL channels hold is not stated in the result file.
- Resistant lines are derivatives; the cell line accession given is that of the parental line.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD083581
- https://europepmc.org/article/PMC/PMC13635510 (PMID 42835630, DOI 10.1016/j.bneo.2026.100281), including supplement mmc1
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD083581/20220713_Req114-SB-Pawlyn_R2.pdResult
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD083581/20220610_Req114-SB-Pawlyn.pdResult
