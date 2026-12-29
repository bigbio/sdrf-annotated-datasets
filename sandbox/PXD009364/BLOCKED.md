# PXD009364 — BLOCKED

`PXD009364` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD009364)) is held in `sandbox/PXD009364/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD009364 is TMT 10-plex (two runs, e011617.raw and e011618.raw) and the channel-to-sample map cannot be recovered uniquely. Tropini et al. Cell 2018 (PMID 29906449) state that 18 mouse samples were split into two sets of nine, with the tenth channel of each plex a pool of those nine. The deposited Metadata_humanized_CT_proteomics_all_detail.xlsx assigns 18 biological samples to reporter channels, but run e011617 lists both 14-S3-0 (day 13, cage 3, mouse 0) and 8-S3-4 (day 7, cage 3, mouse 4) on F1:129C. That leaves e011617 with nine sample IDs on eight distinct channels and 130C unassigned. TMT131 is absent from both runs and is the only channel consistent with the paper's pooled tenth channel, but choosing which of the two F1:129C rows actually belongs on 130C would invent a channel identity. No other deposited file, manuscript table, or data-availability record resolves the collision.

## Public Sources Checked

- PRIDE project record project_record.json: quantification method TMT (PRIDE:0000314); instrument LTQ Orbitrap Elite (MS:1001910); identified PTMs TMT6plex (UNIMOD:737), Carbamidomethyl (UNIMOD:4), Oxidation (UNIMOD:35); sample-processing protocol describes stool, TCA precipitation, in-gel trypsin, TMT; no organism part and no per-channel sample table
- pride_files_all.json: two Thermo raw files (e011617.raw, e011618.raw), peak lists, mouse_proteome.fasta, e011617.mzid.gz, and Metadata_humanized_CT_proteomics_all_detail.xlsx; no mqpar.xml, msf, pdStudy, or other search-parameter file
- probed/e011617.raw header: Orbitrap Elite; Xcalibur method LZGR1_180total_TOP10_ITMS2_FTMS3_30K_newGradient_20150921.LP.meth; sample name 'TMT combo 1'; both CID and HCD activation
- probed/e011617.mzid.gz: Proteome Discoverer search of e011617.raw and e011618.raw against Mus musculus SwissProt plus contaminants; trypsin, 2 missed cleavages; peptide modifications only UNIMOD:737 on K and peptide N-terminus, UNIMOD:4 on C, UNIMOD:35 on M; spectra path contains CorrectedTMT10Label; no reporter-channel sample names
- probed/Metadata_humanized_CT_proteomics_all_detail.xlsx Sheet1: 18 rows with Identifier/TMT Channel, File_name, Sample ID, Day, Sample_type, on_PEG, cage, mouse, control. e011618 channels are unique (126, 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C). e011617 assigns F1:129C twice (samples 14-S3-0 and 8-S3-4) and does not list 130C or 131. Shared-string table contains F1:129C only once, referenced by both rows. No cell comment or style marks either row as corrected
- lit/pmc6061967.xml (Tropini et al., Cell 2018, PMC6061967): cecal-content host proteome from 18 humanized Swiss Webster mice; TMT 10-plex (Pierce); two sets of nine samples plus a tenth channel that combined all nine; LTQ Orbitrap Elite; precursor tolerance 10 ppm; fragment tolerance 0.6 Da; static TMT 10-plex N-terminus and carbamidomethyl; dynamic oxidation, phosphorylation, and acetylation stated in Methods. No per-channel sample key. Table S2 caption is protein-cluster membership for Figure 4, not a TMT layout
- Europe PMC supplementaryFiles for PMC6061967 returned 'not open access'. PMC bin URLs for NIHMS973586-supplement-8.xlsx (Table S2) and supplement-10.xlsx returned a proof-of-work interstitial, so the xlsx bytes were not retrieved. Their captions do not describe a channel map
- Data availability in the paper: proteomics only at PXD009364 (DOI 10.6019/PXD009364); metagenomics, metatranscriptomics, and 16S at https://purl.stanford.edu/kw691rt5031. No Zenodo, Figshare, OSF, Dryad, or GitHub layout cited
- sdrf-tools curated PXD009364: no community SDRF
- PXD009364.clinical.md: no BioSample demographics and no supplementary clinical table that joins mouse to TMT channel

## Files

- `sandbox/PXD009364/BLOCKED.md` — this note
- No SDRF was built (see reason above).
