# PXD055563: BLOCKED (TMTpro channel-to-sample map not available)

## Reason
The 24 raw files are one TMTpro experiment with 12 samples (4 genotypes x 3): 12 total-proteome
fractions (TotF01a, F02-F12) and 12 Fe-NTA phosphopeptide fractions (PhosF01-F12).
No source that was read says which reporter channel holds which sample. No SDRF was built.

## Sources checked
- PRIDE project record, file list (24 RAW, 24 MGF, 1 mzTab) and directory listing: no design file, no MaxQuant parameters or tables.
- mzTab: identification only; no study variables, assays or reporter abundances.
- MGF (TotF02, first part): no sample names. RAW headers (TotF01a, PhosF01, first 200 kB): sample text says only "P22-085, tot/Phos".
- Paper (NIH author manuscript, PMC11549792, efetch XML): "TMTpro reagents ... each of the 12 samples"; no channel assignment.
- Supplementary files from the publisher CDN (mmc1.docx, mmc2.xlsx): figures and tables; no channel assignment.
  Table S3B numbers replicates 1-3 per genotype but names no channel.
- Main figures 4 and 5: genotype-ordered heat maps, no channels.
- GEO GSE265773 (RNA-seq of the same design): sample names, no TMT information.
- Europe PMC fullTextXML returned HTTP 500; supplementaryFiles said the article is not open access.
  The PMC supplement links returned a reCAPTCHA page and were not pursued.
- figshare search by DOI: nothing. The paper cites no code or analysis repository besides GEO.

## Observation from the spectra (not a map)
TotF02 MGF (partial, 4461 MS2 spectra): strong reporters in 126, 127N, 127C, 128N, 128C, 129N, 129C,
130N, 130C, 131N, 131C and 132N. These are the 12 channels used. Their order is not assumed to follow genotype.
Matching reporter intensities to published fold changes would be a reconstruction by inference and was not done.

## What would unblock it
The channel-to-sample table from the submitter or the Mayo Clinic Proteomics Core (project P22-085):
channel (126 to 132N) -> genotype and replicate, confirming that one layout covers both the total and phospho fractions.
The MaxQuant output with named reporter columns would also serve.

## Notes for when it is unblocked
- Two SDRFs: PXD055563-proteome (TotF*) and PXD055563-phosphoproteome (PhosF*, plus variable Phospho S,T,Y).
- Instrument: RAW headers say Orbitrap Eclipse (paper agrees); the PRIDE record says Orbitrap Fusion Lumos.
- Fixed: Carbamidomethyl C; TMTpro on K and peptide N-term. Variable: Oxidation M; Acetyl protein N-term. Trypsin.
- MS2 in the Orbitrap, NCE 36, DDA; 120 min gradient; max fill 150 ms (total) and 200 ms (phospho).
- The search tolerances are not stated in the record or paper.
- Samples: female mice aged 5 days per the figure legends and GEO (methods say 4-6 days); epiphyseal
  chondrocytes, cryopreserved, then plated overnight before lysis. samples_partial.tsv is a draft of the 12 samples.
