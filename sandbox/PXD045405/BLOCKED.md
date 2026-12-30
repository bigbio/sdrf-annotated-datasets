Reason: no-sample-map (351 IDA runs and 8 SWATH runs cannot be assigned to samples; biological replicates are also not established).
Unblock: The submitters supply a table mapping every IDA run and the 8 extra SWATH runs to organism, tissue or cell line, preservation, preparation method and replicate, and say how many animals or donors the replicates represent.

# PXD045405

The deposit holds 420 .wiff runs (351 IDA, 69 SWATH) from rat organs, human tissue and HEK cells.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD045405
- Sample_variables.xlsx, Inferno_factors_HnB.csv, Inferno_factors_HnB_2.csv and both DIA-NN logs: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/03/PXD045405/
- xlsx_file_list.txt (lists only the 200710 ProteinPilot reports; no sample description)
- Supporting Information (no run key): https://doi.org/10.1021/acs.analchem.3c04708.s001
- Five wiff headers: they name the run only. In 200710_NL_MCX_00X6A_IDA_1.wiff the stored sample name is 200710_NL_MCX_00X7A_IDA_1, which the submitters should also check.
- The article itself (https://doi.org/10.1021/acs.analchem.3c04708) is closed access and was not read.

Not opened: the ProteinPilot .group and __FDR.xlsx files (about 0.3 GB each).
No annotation of this study was found under datasets/PXD045405 on origin/main.

## Partial draft

PXD045405-dia.sdrf.tsv covers the 61 SWATH runs of the DIA-NN analysis of rat brain, kidney, liver,
muscle and testis (FF, FF-OCT, FFPE), with sidecars PXD045405-dia.evidence.json and
PXD045405-dia.provenance.json. It is not a complete annotation of the dataset.

SWATH runs left out:
190309_..._13ah, 14ah, 15ah; 190318_..._10am; 190319_..._10aj, 12aj, 14aj, 16aj.
