# PXD026771: BLOCKED (channel-to-sample map not established)

## Reason
The dataset is one TMT multiplex (nine high-pH fractions, 270720_Cristina_F1-F9.raw). The protocol
states that four samples were labelled with TMTsixplex reagents and mixed. The paper (PMID 35732639,
doi:10.1038/s41419-022-05016-z) compares soleus and gastrocnemius of 18-month-old male wild-type and
hH49KIF1 mice (n = 4 animals per genotype), and its Fig. 1F shows four analysed samples. No source
read states which reporter channel carries which of the four samples. The SDRF cannot be built
without that map.

## Sources read
- PRIDE project record (both protocols) and file list.
- Full text of the paper (Europe PMC XML) and its Fig. 1 image.
- Supplement via Europe PMC supplementaryFiles: MOESM1 (supplementary figures and tables; text searched,
  Fig. S2-S3 legend pages viewed), MOESM2-4 (text extracted and searched; no channel terms found).
- Deposited peptides_1_1_0.mzid.gz: names the nine MGF inputs and the search settings; no sample or
  channel assignment found.
- No code or data repository link was found in the manuscript text.

## Sources not read
- `sdrf-tools channel-evidence` failed twice (read timeout on www.ebi.ac.uk).
- PMC direct supplement PDF links returned an HTML page instead of the file (not worked around;
  the same files were obtained from Europe PMC).
- Raw file headers were not read. Only the F1 MGF was inspected for reporter ions.

## Observation that does not give a map
In 270720_Cristina_F1.mgf, summed reporter intensity (10424 spectra, +/-0.004 m/z) is:
126 9.5e6, 127 1.6e8, 128 1.8e4, 129 5.8e7, 130 1.9e7, 131 1.0e8.
Channel 128 is essentially empty. Which four channels hold the four samples is not certain from this
(five show signal), and intensities cannot say which sample is which.

## What would unblock it
The submitters or the CBMSO Protein Chemistry Facility stating, for this run set, the TMT channel of
each of: wt soleus, wt gastrocnemius, hH49KIF1 soleus, hH49KIF1 gastrocnemius, and whether each
channel is a pool of the four animals.

## Related dataset
PXD026722 (edaravone arm of the same study) has different raw files, so this is not a duplicate. The
repository already holds datasets/PXD026722/PXD026722.sdrf.tsv with a channel map (126, 127, 128, 129).
No source for that map was found here. It must not be copied to PXD026771 (128 is essentially empty
here), and its origin is worth checking.
