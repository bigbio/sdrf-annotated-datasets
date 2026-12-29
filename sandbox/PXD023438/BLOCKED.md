# PXD023438: blocked

Reason: contradicting-evidence. It is established that reporters 126-128 are one genotype and 129-131 the other, but public sources disagree on which triplet is rad9 deletion and which is rad9 deletion, exo1 deletion, DNA2-AID. No source states a reporter-mass-to-strain table.

Unblock: the submitters state which TMT reporter ions (126-131) carried the rad9 deletion samples and which the rad9 deletion exo1 deletion DNA2-AID samples, for both experiments (or confirm that one layout applies to both), and which way round the ratio in Dataset EV3 is.

## Established

- Paper: Sanford et al. 2021, EMBO J 40:e104566, PMID 33764556, doi:10.15252/embj.2020104566, PMC8126923. PRIDE lists no publication; the paper cites PXD023438.
- Organism: Saccharomyces cerevisiae. Phosphoproteomics, Fe-NTA enrichment, HILIC fractions, trypsin. TMT 6-plex (Figure EV1C).
- Two experiments that the paper calls independent biological replicates (Figure EV1D): files 111720_..._TMT_F03-F15 (replicate 1) and 120420_..._BR2_TMT_F02-F14 (replicate 2). Three channels per genotype, described as technical replicates (Dataset EV3 legend).
- Both genotypes: 0.02% MMS for 2 h after 15 min with 100 uM auxin (IAA).
- Candidate strains (Table EV1): LSY3755-7A rad9 deletion (inferred: the only auxin-degron-background rad9 strain without dna2-aid) and LSY3801-4A rad9 deletion (exo1 deletion, dna2-aid).
- Comet settings in the deposited pep.xml: trypsin, semi-specific (number of enzyme termini 1), 2 missed cleavages, 10 ppm precursor, fragment bin 0.02; fixed Carbamidomethyl C, TMT6plex K and peptide N-term; variable Phospho STY and Acetyl (peptide N-term). The paper's text says 15 ppm and describes SILAC modifications.
- Instrument: the mzXML header of 111720 F03 says Q Exactive; PRIDE and the paper say Q Exactive HF. To be settled when annotating.

## The conflict

| Source | What it implies for reporters 126-128 |
|---|---|
| Figure EV1C: "Channel 1-3" rad9 deletion, "Channel 4-6" triple | rad9 deletion, only if "Channel 1" means reporter 126; the figure does not say so |
| Dataset EV3 column header: ratio "rad9delta / rad9delta exo1delta DNA2 MAID" | rad9 deletion (with the reporter check below) |
| Dataset EV3 legend, Figure EV1D axis: ratio triple / rad9 deletion | triple (with the reporter check below) |
| Main text and Figure EV1A: Dna2 is depleted by auxin in the triple strain; resection loss lowers Rfa2, Sgs1, Uls1 phosphorylation | triple (with the reporter check below) |

Reporter check: MS2 reporter intensities were read from one fraction per replicate (111720 F06 and 120420 BR2 F02), PSMs from the deposited pep.xml (expect < 0.01), channels scaled to equal totals. log2(sum 126-128 / sum 129-131) per phosphopeptide reproduces the Dataset EV3 values (Pearson r = 0.850 over 978 peptides in replicate 1, 0.797 over 422 in replicate 2; the next best of the 20 three-channel splits gives 0.590 and 0.601). So the published value is 126-128 over 129-131.

The single Dna2 (YHR164C) PSM in each of these fractions is lower in 126-128 (replicate 1: 0.35, 0.33, 0.31 against 1.00, 0.98, 0.93; replicate 2, weaker: 0.75, 0.69, 0.79 against 0.84, 0.89, 1.00; scaled to the highest channel). All Dna2 phosphosite values in Dataset EV3, both replicates, are negative. This points to 126-128 being the triple mutant, opposite to the reading of Figure EV1C with Channel 1 = 126 and to the column header. It is an inference from a marker protein against two source statements, so no channel map was written.

No partial SDRF is provided: genotype is the only compared variable and it is the unsettled one.

## Sources tried

- PRIDE record and file list (26 mzXML, 26 pep.xml; no design or sample sheet).
- Paper text (PMC web page), Table EV1-EV3, Datasets EV1-EV5 (headers and legends; EV3 compared numerically), Appendix/Expanded View figure PDF, review process file (via BioStudies S-EPMC8126923).
- Europe PMC fullTextXML (HTTP 500) and supplementaryFiles (500, later "not open access"); PMC supplement links served a download interstitial; publisher page (503); bioRxiv preprint PDF (429, and too large for the fetch tool). None was worked around.
