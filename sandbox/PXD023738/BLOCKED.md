# PXD023738: not ready for datasets/

The text below is the annotating agent's report.

# PXD023738 - BLOCKED (no SDRF built)

Method-development study (ARP-derivatized carbonyl peptides, one healthy male plasma donor plus oxidized HSA, Synapt G2-Si DDA-IMS). 40 deposited raw runs (.raw.zip).

What is established: every raw file maps to a run name, injection order, group, fraction and SampleId in the deposited Skyline integration reports (Plasma-OxHSA_PeptideIntegration.csv: 11 files; DilSeries_Peptide_Integration.csv: 18; ScaleUp_PeptideIntegration.csv: 11; no deposited raw file is unlisted). Instrument per PRIDE/paper: Synapt G2-Si, human plasma/OxHSA, trypsin FASP, PEAKS.

Why blocked:
- The design is at least six separate analyses of one pooled plasma donor (spike-in enriched vs non-enriched; ARP-OxHSA dilution series 1x/5x/25x; scale-up 0.2 mg vs 2.0 mg at "Week 17" and "Week 20"), each needing its own SDRF (enriched and non-enriched are separate analyses), and most runs belong to groups labelled "Pool" (e.g. "1x Pool 1/2", "200 ug Pool", "Enriched ARP-Plasma-OxHSA (Pool)").
- No source defines what a "Pool" run is (pooled eluates for a spectral library, re-injections, or separate preparations), nor which injections come from the same enrichment as which replicate. Replicate enrichments (triplicate, independent) are described in the paper, but the relation of Pool/Rep/non-enriched runs and of the Week 17/20 preparations to preparations is not given in the PRIDE record, the paper text, or the deposited files read. Under the sample-identity rule this cannot be resolved without guessing the source name structure.
- Supplementary Tables S1/S2 (modification list, search results) could not be read: MDPI and Europe PMC supplement links returned HTTP 403 (not worked around); the Europe PMC supplementaryFiles endpoint returned a figure image, not the tables.

What would unblock: the authors' definition of "Pool" runs and the sample-preparation map (which injections come from which enrichment batch) per experiment.
Sources used: PRIDE record, Europe PMC full text (PMC7999155), the three Skyline integration CSVs from the deposit. No evidence manifest or provenance record was written (no SDRF).
