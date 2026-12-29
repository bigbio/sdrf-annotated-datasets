# PXD001283: BLOCKED (out of scope: not MS proteomics)

## Reason
The deposit is a single MALDI (AP-SMALDI) mass spectrometry imaging experiment of phospholipids
in one mouse urinary bladder tissue section. It measures lipids (and heme), not proteins or
peptides. There is no digestion, no peptide or protein identification and no proteomics search,
so an ms-proteomics SDRF (cleavage agent, protein modifications and so on) would not describe it.
No SDRF, evidence manifest or provenance record was written.

## Public evidence
- PRIDE project record, https://www.ebi.ac.uk/pride/archive/projects/PXD001283
  - Title: "Mass spectrometry imaging of phospholipids in mouse urinary bladder (imzML dataset)".
  - Description: spatial distribution of phospholipids in a tissue section, MALDI MS imaging.
  - Sample processing: DHB matrix, m/z 100-1000 "for measurements of phospholipids", lipid
    assignments confirmed by MS/MS from tissue.
  - PTM field: "No PTMs are included in the dataset".
- Deposited HR2MSImouseurinarybladderS096-results.csv: the listed ions are PC, SM and PE lipids,
  heme and one unknown.
- Publication: Roempp et al. 2010, Angew Chem Int Ed 49:3834-3838, PMID 20397170,
  doi:10.1002/anie.200905559.

## Not read
- Publication full text and supporting information: closed access, no open copy in Europe PMC or
  Unpaywall. Publisher and figshare routes were not tried, since the deposit itself settles scope.
- The imzML header: a partial (range) download was refused with HTTP 403 and was not retried.

## What would unblock
Nothing within the current scope. It would need a decision by the corpus maintainers to accept
non-proteomics (lipid/metabolite imaging) datasets, with a suitable template. Recommendation:
skip this accession.
