# PXD008307: BLOCKED

## Reason
The data are TMT 6-plex, but no accessible source says which sample (patient or donor, LSC or non-LSC
population) was labelled with which reporter channel in any pool. An SDRF needs one row per channel,
so none was built. No channel map was inferred.

## What was checked
- PRIDE record and file list (162 raw files, 10 .msf search results; no design or annotation table).
  The protocols state TMT 6-plex but give no channel assignment.
- Publication (PMID 29144447, doi 10.1038/nature24294): only the abstract is open. Europe PMC holds no
  full text or supplement. The publisher article and static supplement URLs returned HTTP 503.
- Author Correction (PMID 30069041, doi 10.1038/s41586-018-0403-9): a web search summary says it adds
  Supplementary Data 4, describing the sampling and labelling strategies. Publisher returned HTTP 503.
  Europe PMC supplementaryFiles returned 404.
- Follow-up paper (PMID 32556243, doi 10.1182/blood.2019003654): publisher and ScienceDirect returned HTTP 403.
- MDC repository records for both papers: no file link found. Lund repository record for the follow-up:
  no file link found.
- figshare search by article DOI: no items.
- Reuse paper PMC9250932: cites the dataset as LSC and non-LSC fractions of AML samples; no channel map
  found in its text.
- Parts (first 60 MB) of nine of the ten .msf files: TMT 6-plex method with bare tag names 126-131;
  no sample names found. The tenth (HD48 core set) was not retrieved. Custom ratio definitions in the
  HD20 "with annotation" file do not say which sample is in which channel. The files were not read in full.

## What would unblock it
Supplementary Data 4 of the Author Correction (or an equivalent table from the authors), giving for each
pool the sample and cell population in each TMT channel, plus what the pool names mean
(for example B06DD13ext, DD06B06ext, HD48ext) and which AML samples or donors they refer to.
Someone with journal access can download it.

## Notes for the later annotation
- Runs by pool (PXD008307.runs.tsv): 130624 series HD20, HD48, DD08, DD13 (fractions 17-32 each);
  131001 series B06, B06DD13ext, DD06, DD06B06ext, HD48ext (16 each; B06DD13ext_1-10 plus B06DD13_11-16); 20130308 series HD20 (18 runs).
  These are file name tokens, not verified sample identities.
- The .msf file named DD06DD08ext contains the runs named DD06B06ext. Check this with the authors' table.
- Seen in the .msf files read: static Carbamidomethyl (C); DD08 also shows TMT6plex (K, N-term) and
  dynamic Oxidation (M). Confirm per search file. PRIDE states LysC, 2 missed cleavages, 10 ppm precursor.
- PRIDE lists LTQ Orbitrap Velos; the protocol says Orbitrap Velos Pro. Check the raw headers.
