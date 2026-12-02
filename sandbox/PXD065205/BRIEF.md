# PXD065205 SDRF annotation report

## Study
High conservation of translationally significant (translation-enabling) RNA editing sites in hyper-editing ferns (Kwok van der Giezen et al., Mol Biol Evol 2025; DOI 10.1093/molbev/msaf241, PMID 41024750, PMC12548569; open access, full text read via Europe PMC fullTextXML; the Shotgun Proteomics Methods section cites PXD065205 itself). Proteomics part: shotgun proteomics of Marsilea mutica chloroplast thylakoid fractions, Agilent 6550 Q-TOF, submitter lab UWA (Duncan/Small).

## Scope, evidence and decisions
Status: sandbox. 12 rows, ms-proteomics + plants (v1.1.0).

- Deposited vs annotated: PRIDE FTP listing and PROXI show 12 data files CathyA-F01..F12.mzML (the only run files), plus two Comet/Percolator pepXML files, edited/unedited result CSVs and edited/unedited FASTA. All 12 mzML runs are annotated (1 row each, label-free). The FTP listing and PROXI both agree (12).
- One biological sample (thylakoid prep from open M. mutica fronds, 30 g, pond-grown, collected end of night), trypsin digest, concatenated high-pH fractionation; F01..F12 = fraction identifier 1..12 (INFERRED from file names; paper does not number the fractions or state 12).
- No vendor raw files are deposited; the submitter converted to mzML with MSConvert (stated in Methods). comment[data file] therefore carries the mzML names (nothing else exists). The BigBio gate prints an advisory peak_list_data_file for this; unavoidable.
- Instrument: Agilent 6550 QTOF LCMS (paper) = PX record MS:1002783 "6550 iFunnel Q-TOF LC/MS" (verified in OLS).
- Organism Marsilea mutica NCBITaxon:167748 (verified in OLS; also PX record).
- Acquisition = DDA is INFERRED (shotgun proteomics, MS2 matched with Comet); the Methods do not say DDA.
- Fractionation method hpHRP (PRIDE:0000564) from "concatenated high pH fractionation" (stated).

## Left not available / not applicable
- organism part, developmental stage, strain/cultivar, cell type: not available (source tissue is "open fronds"; no PO/UBERON term verified for frond, and thylakoid is a subcellular fraction; cultivar and stage not stated). 
- disease, treatment: not applicable (wild-collected plants, no experiment).
- dissociation method, precursor/fragment tolerance, reduction and alkylation reagents, modification parameters: not available. The Methods defer to Duncan et al. 2017 and state no search parameters. The deposited pepXML (search_summary holds the Comet modifications/tolerances) could not be read: PRIDE FTP file downloads timed out in the cloud browser (upstream connection timeout) for checksum.txt, UneditedUniques.csv and the 7 MB pepXML. This is the main thing that would turn the file into annotated.
- Optional columns omitted (factor value: nothing is compared; BigBio advisory no_factor_value).

## Conflicts
- PX keywords contain "Masrsieal" (typo); PX modifications field says no PTMs (not evidence, search params unread).
- PX title says "translationally significant"; the published title says "translation-enabling" (same paper).

## Judgement calls for a reviewer
1. mzML in comment[data file] (no raw deposited). 2. DDA inferred. 3. Fraction numbering inferred from F01-F12. 4. Single source sample, biological replicate 1 (file prefix "CathyA" assumed one sample; Methods describe one thylakoid prep). 5. Modification and tolerance columns left not available because the pepXML could not be fetched.

Scratch: /home/claude/au1/scratch/PXD065205/ (proxi_summary.txt, paper_methods_PMC12548569.txt).

## Review status
pending
