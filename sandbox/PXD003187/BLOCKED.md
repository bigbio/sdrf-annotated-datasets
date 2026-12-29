# PXD003187 - Human cTnT fragmentation in serum

Reason: no sample-to-file map. The incubation runs are labelled only by letter and number (A1-E5 in three batches), and no public source read ties them to gel bands, incubation conditions or experiments; the dilution concentrations and the rep1-rep6 runs are also undefined.

Unblock: the submitter (or the paper's methods, figures and supplement) provides, per raw file, gel band, incubation condition, independent experiment and, for dilution runs, cTnT concentration.

## Public sources checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD003187
- Europe PMC record for PMID 26772903: abstract only, not in PMC
- Publisher DOI 10.1016/j.jprot.2015.12.028: subscription only (OpenAlex lists no open copy)
- Maastricht repository page of the submitter's dissertation: HTTP 403, not retried
- Web search for the dissertation and gel-band layout: no layout found
- Raw file headers (first 20 kB) and one .msf file: https://ftp.pride.ebi.ac.uk/pride/data/archive/2016/01/PXD003187/

## Notes for a later annotation
- Human serum spiked with cTnT, anti-cTnT immunoprecipitation, SDS-PAGE bands, in-gel trypsin, IAA alkylation, Q Exactive, targeted SIM with dd-MS2.
- The .msf read (A1) lists dynamic oxidation, one static modification, 10 ppm / 0.1 Da, 2 missed cleavages.
- 89 raw files include synthetic peptide standard, collision energy optimisation, a negative control, a dilution series, a trypsin control and incubation runs.
- 20150205_incubationL_B1.raw has the same size as 20150205_incubation_B1.raw (possible duplicate, not verified).
- Several 20150205 files were renamed after acquisition (for example incubation_B3 was acquired as KCL_B4), so acquisition names and deposited names differ.
