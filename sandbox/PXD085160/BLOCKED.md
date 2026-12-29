# PXD085160: blocked

Reason: no-channel-map. No published or deposited source gives the TMTpro channel to sample map, and part of the channels of both multiplexes cannot be identified at all.
Unblock: The submitter provides, for each of the two plexes (the Fr1-12 plus phospho runs named "B" and the Fr1-6 runs named "C"), the sample (tissue or embryo age, Oskar-TurboID or control, biological replicate) in each of the 18 TMTpro channels, including what the phospho runs measure.

## What was checked

- PRIDE record and file list; the deposited Sample_intake_form xlsx is the facility's blank form with its example entry, with no sample information for this study.
- Paper (PMID 43102932, PMC13814113, DOI 10.1126/sciadv.aeh0765), supplementary PDF and tables S1-S7, taken from the PMC Open Access distribution. The publisher link answered 403 and Europe PMC supplementaryFiles answered 500.
- The paper describes a 12-plex pilot (ovary and 0-90 min embryos, Oskar-TurboID and matched controls, triplicate) and a time course of 8 stages in duplicate (16 samples). Neither statement gives channels.

## What reporter ions show (one fraction per plex, agent analysis, not a submitter statement)

- C (Fr1): 16 channels match the time-course columns of Tables S3 and S4. Channels 128C and 129N carry strong signal, behave as a replicate pair, and match no published sample.
- B (Fr1): peptide values in Table S1 match channels 126-129N (ovary). All 18 channels carry signal, although the paper describes 12 samples. Which of the other triplets are the 0-90 min embryos and controls is not established (comparison with Table S2 is weak, Pearson r below 0.5), and six more channels belong to samples the paper does not describe.

See partial_channel_map.tsv. An SDRF needs every channel of each run, so no SDRF was built.
