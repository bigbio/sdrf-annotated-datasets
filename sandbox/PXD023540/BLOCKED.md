# BLOCKED: PXD023540 - duplicate of PXD023538 (same six RAW files)

## Reason
All six RAW files (EE081020_SARS2Inhib_Nterm_A-F.raw) have the same names, sizes and PRIDE SHA-1
checksums as those of PXD023538, which is already annotated in datasets/PXD023538/.
PXD023540 is a second MaxQuant search ("Enriched - Variable Search") of the same acquisitions.
It adds no sample, channel or run.

## Evidence consulted
- PRIDE records and file lists of PXD023540 and PXD023538
- Meyer et al., Nat Commun 2021;12:5553 (PMID 34548480, PMC8455558, doi 10.1038/s41467-021-25796-w)
- PXD023540 mqpar.xml, parameters.txt, summary.txt, TMT randomisation CSV
- PXD023538 proteinGroups.txt and SDRF; Cellosaurus CVCL_0574

## What would unblock it
A decision that a separate re-search accession of already-annotated RAW files gets its own SDRF.
The corpus has such cases (for example PXD021152 and PXD021402 share RAW file names).
The data itself is not missing anything: PXD023540-candidate.sdrf.tsv is a complete, unreviewed
72-row annotation that can be renamed to PXD023540.sdrf.tsv (with its evidence and provenance files,
regenerating the provenance record under the new name) and sent to review.

## Differences of the candidate from datasets/PXD023538
- TMTpro on lysine is Variable (this search), Fixed in PXD023538.
- characteristics[organism] is Chlorocebus sabaeus (Cellosaurus, searched proteome); PXD023538 and
  the PRIDE record use Chlorocebus aethiops. A person should settle this for both.
- The infection value is written "SARS-CoV-2 infection" (PXD023538: "SARS-CoV-2").
- Same channel-to-condition-and-replicate map.
