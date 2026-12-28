# PXD038580: blocked

Reason: replicates-unknown. No public source says what the three runs per tissue are (independent plants or pools, or repeated preparations or injections of one sample).
Unblock: The submitter states, for each of the nine raw files, the tissue and the plant or pool it came from, and whether files _1, _2 and _3 are biological or technical replicates.

## Deposit
- Dipsacus asperoides, label-free DDA, nine raw files: P20210502175_YN_{H,Y,ZG}_{1,2,3}.raw, plus txt.zip (MaxQuant output).
- The paper (https://doi.org/10.3389/fpls.2023.1134352, PMC9950739) says that proteomics covered root, leaf and flower. Reading H, Y and ZG as flower, leaf and root is an inference from the run names; no source states it.

## Sources checked for the replicate design
- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD038580): no replicate statement. The data processing text says the raw data "for each sample" were combined and searched.
- Full text from Europe PMC: no replicate statement for the proteomics. Section 2.1 says fresh samples were collected in Baoshan, Yunnan, and separated into five tissues; it gives no number of plants or pools.
- Supplementary DataSheet_1.docx: Supplementary Table 1 lists replicates 1-3 per tissue for Illumina RNA sequencing only. It does not describe the proteomics runs. The proteomics figures (Supplementary Figures 5-7) show one entry per tissue.
- Supplementary Table_1.xlsx: Supplementary Table 6 gives "Average LFQ intensity" per tissue, without saying what was averaged.

The p-values in Supplementary Table 5 suggest repeated measurements per tissue, but not whether they are biological or technical. Run suffixes do not establish this.

## Not read
- txt.zip: the PRIDE server answered a header request with HTTP 403; no other route was tried. Search modifications and tolerances were therefore not verified.
- Raw file headers were not read. PRIDE lists Q Exactive HF, while the paper and PRIDE protocol text say Q Exactive; this is also unresolved.
