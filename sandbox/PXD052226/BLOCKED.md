# PXD052226: BLOCKED

## Reason
The relation between the three proteomics runs per condition is not established by public evidence. The draft SDRF
files give the three runs one source name and number them as technical replicates. That is an inference from the
acquisition sample names (suffix 1 to 3 after the load), equal load and consecutive acquisition; neither the paper,
its supplement nor the PRIDE record says so. The corona names carry no sample number, so the inference is weaker there.
The "three independent experiments" in the paper refers to the cell assays of Fig. 5, not to the proteomics runs.

## What would unblock it
A statement from the submitters on whether the three runs per condition are injections of one sample or independent
preparations.
- One sample: keep the source names and technical replicates.
- Independent preparations: one source name per run and `characteristics[biological replicate]` 1 to 3.

## Established
All 24 deposited runs are covered. Condition per run, instrument, acquisition and search settings are supported by the
PRIDE record, the article (doi:10.1039/D4NA00743C, PMC11465410) and the raw-file headers. Two independent agent reviews
were run; the second passed both files and accepted the grouping as a documented inference. An automated review of the
pull request then objected to it, and the dataset was moved here because the grouping is not established.
