# PXD026725: blocked

Reason: no-channel-map for 001_J30-1_C18.raw to 012_J30-1_C18.raw (12 high-pH fractions of one TMT set). No public source assigns reporter channels to samples.
Unblock: a channel-to-sample table (channel, condition, replicate) from the submitters, or from the article supplement (Dataset S3) if it names the channels.

The whole accession is incomplete and held in sandbox.

The AP-MS SDRFs (PXD026725-apms, PXD026725-apms-rnase) are UNREVIEWED drafts. Their biological replicate numbers are INFERRED from two files per condition plus the article's statement of two or three biological replicates; no source states them for these runs.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD026725
- Design sheet (fraction numbers only, "TMT9plex"): https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/08/PXD026725/rawfile_description.xlsx
- Article text (TMT 10-plex, no channel assignment): https://pmc.ncbi.nlm.nih.gov/articles/PMC8433555/
- Search export mascot_daemon_merge__F051541_.mzid.gz (search settings section) and the header of 001_J30-1_C18.raw (sample name "TMT_Fraction 1")
- Supplement: PNAS returned 403, PMC served a bot-check page, Europe PMC reports the article is not open access. Not read.

Known search settings for a later annotation (from the deposited export): Q Exactive HF, TMT6plex K and N-term fixed, Carbamidomethyl C fixed, Oxidation M variable, strict trypsin with 3 missed cleavages, 5 ppm and 0.01 Da, HCD 35% NCE.
