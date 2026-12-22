# PXD030485 annotation blocked

PXD030485 ("Mouse inguinal white adipose tissue (iWAT) LC-MS", PRIDE, announced 2025-03-24, Institut Pasteur de Montevideo) has 24 deposited RAW files, a Q Exactive Plus, Mus musculus (NCBITaxon:10090), and per-file search output `.txt` files. The record says "Dataset with its publication pending" and the description is one line (whole tissue and isolated mitochondria from iWAT, diet-induced obesity mouse model, "with or without SANA").

The run -> sample key cannot be stated from any source checked:
- **Paper:** none linked. A web search found no paper citing PXD030485; the one bioRxiv hit checked (2020.07.08.194167) is an unrelated eWAT study.
- **Group codes:** `SANA` is never expanded (treatment? genotype?), and the HFD vs SANA contrast, the whole-tissue vs `mito` split and the replicate tokens (HFD 0/1/3, SANA 0/30/50, mito 1/2/3) are only filename tokens. The `_1` suffix pairs (e.g. `190314_HFD_iWAT_0.raw` / `..._0_1.raw`) could be technical repeats or something else; no source says which.
- **Methods:** digestion, enzyme, labelling (label-free assumed), diet duration and animal details are not stated anywhere; PRIDE lists only MOD:00397 (iodoacetamide) and MOD:00425 (hydroxylation) with no search settings.

**Evidence checked:** PROXI full record (file list re-derived: 24 raw, 12 search-output txt, 2 fasta, checksum.txt); web search. Not yet read: the 12 search-output `.txt` files (MaxQuant-style?) for search parameters or experiment names; the FTP folder `https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/03/PXD030485/`.

**To unblock:** the publication or authors' sample sheet defining SANA, the diet/treatment groups, replicate numbers and the `_1` repeat files; the search `.txt` headers may give modification parameters and experiment names.
