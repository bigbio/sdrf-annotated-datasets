# PXD030332: BLOCKED

Reason: spec-limitation. 308 of the 311 raw files are HDX-MS exchange runs acquired as MS1 full scan only. comment[proteomics data acquisition method] is required by ms-proteomics 2.0.0, accepts no reserved word, and must be a descendant of PRIDE:0000659. No descendant describes MS1-only acquisition. Writing DDA or DIA would contradict the raw-file methods.
Unblock: the SDRF specification / PRIDE CV needs a term (or an allowed reserved word) for MS1-only full-scan acquisition, or a curator decides how HDX-MS exchange runs are to be encoded. The sample-to-file mapping is already establishable (below).

No SDRF was built. An SDRF of only the 3 MS/MS peptide-mapping runs would drop the whole experiment.

## Sources checked
- PRIDE record and file list (311 RAW, 3 MGF): https://www.ebi.ac.uk/pride/archive/projects/PXD030332
- Paper (PMID 36202818, PMC9537594) with Supplementary Information (Supplementary Table 5), supplementary PDFs and Source Data workbook.
- The first 16 kB of all 311 raw files (instrument, method file name, creation time): evidence/raw_headers.json
- The embedded method text of one exchange run of each instrument series and of the MS/MS runs.
- The descendants of PRIDE:0000659 in OLS, the template YAML and the specification section on acquisition method.

## What a later annotation can use
File names are <measured protein>_<complex>[_Apo]_<seconds or t0>_<1-3>, with R1/R2 for the biological replicate (no tag = R1). The paper states two biological replicates with three technical replicates each. The 308 names all parse into 2 measured proteins (CA A92E, GST-CPSF6(261-358)) x WT/dFG x free/bound x 2 replicates x times 0, 10, 30, 60, 300, 900, 3600 s.
- CaAE_* (152 runs): Exactive (MS:1000649), 8 min full scan, R=100,000 in the method read.
- GSTCPSF6* (156 runs): Q Exactive (MS:1001911), HDX_8_min_70k method, full scan R=70,000 in the method read.
- *_MSMS_* (3 runs): Q Exactive, 70 min data-dependent, TopN 10, NCE 25 with 20% stepped NCE; one each for CA A92E, GST-CPSF6 and GST-CPSF6 dFG.

## Disagreements and open points
- Instrument: PRIDE lists Q Exactive and Q Exactive HF, and its protocol says QExactive. Headers show Exactive for the CaAE series and Q Exactive otherwise; no HF was seen. The paper agrees with the headers.
- Time points: Supplementary Table 5 lists 10 and 30 s for the GST-CPSF6 experiments and 10, 30, 60, 900, 3600 s for the CA experiments. The deposit holds 0, 10, 30, 60, 300, 900, 3600 s for all; 300 s is named only by the file names.
- CPSF6 to CA ratio in the CA experiments: PRIDE 1:3, paper 0.8:1.
- MS/MS tolerances: PRIDE and paper both state precursor 0.6 Da and fragment 8 ppm, which look transposed. No search parameter file is deposited.
- MS/MS selection: PRIDE and paper say the five most abundant ions; the method reads TopN 10.
- Undeuterated controls in the GST-CPSF6 series: per replicate, t0_1 and t0_3 are named Apo and t0_2 is not.
