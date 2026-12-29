# PXD016704 - BLOCKED (TMT channel-to-sample map unavailable)

Dataset: "NanoFreeProteomics (NFP) Compared to Conventional nanoLC based proteomics" (Orsburn et al., Proteomes 2022, 10(1):3, doi:10.3390/proteomes10010003). Mus musculus, TMT-labelled, one pooled multiplex split into 24 high-pH fractions and analysed twice (nanoLC, `SleasyNanoTMT_F*.raw`; standard flow, `BCO_TMT_Vanquish_F*.raw`), 48 raw files, Q Exactive, Proteome Discoverer.

Reason: no source read assigns samples or conditions to the reporter channels. The paper says one flask was prepared "per condition" without naming the conditions. The loaded channel set also conflicts: the paper lists 129N, 129C, 130N, 130C, 131N, 131C (last pooled) but also discusses 128C; the supplementary quantification uses 128C, 129N, 129C, 130N, 130C over 131; reporter signal in the deposited peak lists (partial read of the standard-flow file) is present in all seven of 128C to 131C. The cell line is only called "BalbC", so cell line and organism part cannot be established either.

Unblock: from the submitter, the sample or condition in each TMT channel, the pooled channel, and the cell line name.

Checked: PRIDE record and file list; paper full text (Europe PMC); supplementary workbook (all four sheets; PMC open-access bucket); deposited mzIdentML and mzTab of the standard-flow search; reporter region of part of its peak list. Not read: the bioRxiv preprint full text (doi:10.1101/2020.02.25.964379; bioRxiv rate-limited, Europe PMC error); only its abstract was seen.

Public record: https://www.ebi.ac.uk/pride/archive/projects/PXD016704
