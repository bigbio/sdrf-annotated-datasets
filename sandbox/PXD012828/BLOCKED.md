# PXD012828 - BLOCKED (no TMT channel-to-sample map)

## Established
- Publication: Tovell et al., ACS Chem Biol 2019;14:882, PMID 30978004, DOI 10.1021/acschembio.8b01016 (PMC6528276).
- Sample: human HEK293 Halo-VPS34 knock-in cells (clone 56 was taken forward in the paper), 300 nM HaloPROTAC-E for 4 h versus untreated/DMSO ("Mock"), in quadruplicate (main text).
- One 8-channel TMT set (supplement: "the complete TMT labelled 8 samples were then combined"), reagents searched as TMT10plex; 30 high-pH fractions, F1-F30, one raw file each, all 30 in the deposit.
- Lys-C then trypsin; iodoacetamide; Orbitrap Fusion Lumos; SPS-MS3 (CID 35% MS2, HCD 65% MS3).
- Deposited Mascot XML headers (F257376-F257384): human Swiss-Prot, Trypsin/P, 2 missed cleavages, 20 ppm, 0.5 Da; fixed Carbamidomethyl (C), TMT10plex (K and N-term); variable Oxidation (M) only.

## Disagreements between sources
- The PRIDE data protocol says a mouse UniProt database; the Mascot XML, the supplement and the cell line are human.
- The supplement also lists variable Phospho (STY) and 0.6 Da fragment tolerance; the deposited search headers show neither.

## Channel map: what was checked
- Main text and supplementary PDF: no tag-to-sample assignment, and the 8 tags used are not named.
- Supplementary Table S1 (XLSX): only abundances grouped as Mock and HPE, no per-channel columns.
- PRIDE files: 30 raw files, 9 Mascot XML files, one zip of the same 9 XML files; no design file or PD result/study file. Only the XML headers were read.
- figshare records of the paper: the same supplementary PDF and XLSX.
- No code or data repository other than PRIDE was found cited in the main text.
- Raw files were not downloaded. Reporter intensities could at most suggest which channels are depleted in VPS34; that would be an inference, not a stated map, and would not give replicate identity.

Reason: neither the publication, its supplement nor the deposit states which TMT channel holds which of the four Mock and four HaloPROTAC-E samples, or which 8 of the 10 tags were used.
Unblock: the submitter provides the channel table (TMT tag, condition, biological replicate) or the Proteome Discoverer study/result file with these sample annotations.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD012828
- https://europepmc.org/articles/PMC6528276
- https://doi.org/10.6084/m9.figshare.8021207 (10.1021/acschembio.8b01016.s002)
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2019/11/PXD012828/
