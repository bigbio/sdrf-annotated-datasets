# PXD027246 annotation blocked

PXD027246 (lagoon sponge Amphimedon navalis, thermal stress; Victoria University of Wellington; "Increased cellular detoxification, cytoskeletal activities and protein transport explain physiological stress in a lagoon sponge", DOI 10.1242/jeb.242820 in revision 1) has 18 deposited RAW files on an Orbitrap Fusion Lumos: `AN26_1..6`, `AN28_1..6`, `AN30_1..6`. Also deposited: `Amphimedon_txt.zip` (search output), `uniprot-Amphimedon-400682-8-8-20.fasta`, `checksum.txt`.

No defensible SDRF can be written from the evidence reachable:
- **Paper:** revision 2 of the PX record (2023-11-14) says "Dataset with its publication pending". The abstract says sponges were held at 26 C ambient, +2 C and +4 C for four weeks, which suggests AN26/AN28/AN30 = 26/28/30 C, but this is only an inference from file prefixes. Methods (digestion, enzyme, labelling, search settings, replicate structure, tank/sponge-to-file mapping) were not obtained: the PMC search for the DOI and title returned no result, Europe PMC REST errored, the journal page was blocked by the permission prompt.
- **PX record:** no sample or sample-processing fields beyond title/abstract; modifications field says "No PTMs"; no SDRF.
- **Deposited search output:** `Amphimedon_txt.zip` (probably MaxQuant txt) would give search parameters and perhaps the experiment design (Experiment column per raw file), but the PRIDE FTP folder timed out twice in the cloud browser ("connection timeout"), so it was not read. Instrument model from the PX record only (not verified from raw headers).

Evidence checked: PX proxi record (saved in scratch as `px_summary.txt`, `rawfiles.txt`); PMC search by DOI and title; Europe PMC REST (failed); journal page (blocked); PRIDE FTP directory (timeout).

**To unblock:** the paper Methods (or the authors), and/or the contents of `Amphimedon_txt.zip` (`parameters.txt`, `summary.txt`, `experimentalDesignTemplate.txt`) to confirm label-free vs labelled, enzyme, modifications, tolerances and the mapping of `AN26/28/30_1-6` to temperature and replicate. With that, a 18-row label-free SDRF (organism Amphimedon, NCBITaxon 178513) is likely straightforward.
