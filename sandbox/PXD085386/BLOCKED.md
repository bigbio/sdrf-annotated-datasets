# PXD085386 — BLOCKED

`PXD085386` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD085386)) is held in `sandbox/PXD085386/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The relationship of the four DIA runs (EV_1 to EV_4) to biological samples cannot be established. No publication exists (ProteomeXchange lists it as pending). Nothing inspected says whether they are independent E. lactis vesicle preparations (biological replicates) or aliquots of one preparation processed separately. The only replicate statement in the deposit ('three replicates') belongs to an in-gel MaxQuant / Orbitrap Fusion Lumos / 60 min protocol that does not match the four Astral DIA runs. Writing distinct source names, numbered or with biological replicate omitted, would assert a sample size that is not evidenced (SDRF v2.0.0 section 9.2). Candidate for sandbox/ pending depositor confirmation. No samples.tsv, technical.tsv, templates.txt, evidence_manifest.json or SDRF was written, on purpose.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD085386
- http://download.iprox.org/IPX0019975000/IPX0019975002/IPX0019975002.xml
- https://www.iprox.cn/page/project.html?id=IPX0019975000 (project and subproject records, including sample and experiment protocol text)
- http://download.iprox.org/IPX0019975000/IPX0019975002/search.rar (result tables; the QC and CV PDFs were not opened as documents)
- http://download.iprox.org/IPX0019975000/IPX0019975002/rawdata.rar (member listing, partial headers of all four .raw files, instrument method of EV_1, complete Spectronaut .sne)
- http://download.iprox.org/IPX0019978000/IPX0019978002/IPX0019978002.xml (companion deposit PXD085523, MRSA biofilms treated with El-EVs: metadata XML only, its data files were not opened)
- sdrf-probe lit search and web search for PXD085386, E. lactis Acc-26 and El-EVs: no origin paper or preprint found
- https://api.ncbi.nlm.nih.gov/datasets/v2alpha/genome/accession/GCF_026953455.1/dataset_report

## Files

- `sandbox/PXD085386/BLOCKED.md` — this note
- No SDRF was built (see reason above).
