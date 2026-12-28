# PXD072649: TMTpro 18-plex phosphoproteome and proteome of mouse early embryos

Reason: no-channel-map. No public source says which embryo stage or replicate is in which of the 18 TMTpro channels.

Unblock: The submitter provides the channel-to-sample table (stage and replicate for 126 through 135N) for the proteome and the phosphoproteome plexes, or a publication that states it.

## Checked

- PRIDE project record and file list (30 high-pH fractions, 5 phosphopeptide fractions, 2 MaxQuant archives). No references, no sample or design file in the file list. The description speaks of "early embryos", "oocytes/embryos per stage" and "replicate" without naming the stages or the number of replicates.
- Both MaxQuant archives: mqpar.xml lists 18 TMTpro labels with no sample names, and the experiment fields of the proteome search are empty. parameters.txt and summary.txt give search settings only. The spreadsheet in the phosphoproteome archive is a peptide table with numbered reporter columns.
- Header of one proteome and one phosphoproteome raw file: acquisition method and file paths, no sample or channel annotation seen.
- Europe PMC query for the accession (no hit) and web searches: no publication or preprint of this study found.

## For a later annotation

- Two analyses, to be written as separate SDRF files: proteome (TMT18_mmEmbryoDev_HPRP_F1 to F30) and phosphoproteome (phos_TMT18_mmEmbryoDev_STF_F1 to F5).
- MaxQuant 2.2.0.0, Trypsin/P, up to 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), plus Phospho (STY) in the phosphoproteome search; fragment tolerance 20 ppm; main search precursor tolerance 4.5 ppm.
- Instrument: Orbitrap Fusion Lumos (PRIDE record).
