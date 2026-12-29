# PXD022551: BLOCKED (no channel-to-sample map)

## Reason
The study is a single IBT 10-plex experiment (isobaric tags). It has 9 biological samples: Crassostrea
hongkongensis hemocytes from PBS-injected controls, V. alginolyticus WT-injected and V. alginolyticus
delta-vscC-injected oysters, three replicates each (PMID 34621277, doi:10.3389/fimmu.2021.746017,
Materials and Methods). No source consulted says which IBT channel carries which sample, or which channel
is unused or holds something else. No SDRF was built, so no evidence or provenance files were written.

## Sources checked
- PRIDE record: protocols only, no channel assignment.
- PRIDE file list: Rawdata_1..5.tar.gz and dat.tar.gz; no design, sample sheet or quantification table.
- dat.tar.gz: one Mascot result, F16FTSSCKF3144_I-hAaHT003_rep1.dat. QUANTITATION=None; it lists the
  IBT10plex modification but no channel or sample names.
- Article full text (PMC8490866): no channel assignment. Figure 3 heatmaps group 3 control, 3 WT and
  3 delta-vscC columns without channel labels. The images of Figures 1, 2 and 4-7 were not inspected,
  only their captions.
- Supplement (figshare 10.3389/fimmu.2021.746017.s001): DOCX text and Supplementary Tables 1-4; no channel
  assignment. Images embedded in the DOCX were not inspected. Europe PMC supplementaryFiles returned HTTP 500.
- Start of one raw file (P170175_6.raw): acquisition and LC method strings; no sample or channel names seen.
- `sdrf-tools channel-evidence` did not run (read timeout from www.ebi.ac.uk, twice); the sources above
  were checked by hand. The article cites no code or data repository other than PRIDE.

Column order in the heatmap, and reporter intensities matched against its z-scores, are not a documented
channel map and were not used.

## What would unblock it
The submitters' or BGI's IBT labeling sheet or IQuant sample definition: the reporter channel for each of
the 9 samples (with replicate number), and the content of any remaining channel.

## Facts established, for a later annotation
- Organism: Crassostrea hongkongensis. Material: hemocytes (PRIDE says organism part "blood").
- Trypsin. Mascot search: Carbamidomethyl (C), IBT10plex (K) and (N-term) fixed; Oxidation (M) and
  IBT10plex (Y) variable; precursor 20 ppm; fragment 0.05 Da.
- Instrument: Q Exactive (PRIDE; raw header). Acquisition: DDA, HCD.
- Fractions: protocol says 20; the Mascot result holds spectra from 20 input files (File43044-File43063).
  Raw names are P170175_<n>.raw inside the archives. Only part of the archive listings could be read
  (transfers were cut off): seen n = 1, 3, 6, 7, 13, 14, 17, 18, 20, plus 10 from an earlier attempt.

## Discrepancies to resolve at annotation time
- The PRIDE sample protocol also describes a Q Exactive HF-X method (60,000/15,000 resolution, NCE 27);
  the article and the raw header point to a Q Exactive.
- PRIDE data processing names ProteinPilot/PSPEP for FDR; the article names Percolator.
- Deposited files are tar.gz archives of raw files, so comment[data file] needs a decision on how to
  reference files inside archives.
