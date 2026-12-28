# PXD003144 - BLOCKED (run-to-sample map and replicates not established)

PUNCH-P nascent-proteome study of mouse C2C12 myotubes (untreated, LPS/IFN-gamma 4 h and 16 h, plus non-biotin control runs), label-free DDA on a TripleTOF 5600+ with tryptic on-bead digestion (Coleman et al. 2022, PMID 35028803, doi 10.1007/s10753-022-01622-3).

Reason: the condition of most runs follows from the deposited file names and from the input lists inside the four ProteinPilot result files, but the biological sample of each run does not. The paper states three independent preparations per condition without naming files. Untreated has four runs under two labels (Cath_A, CathAScx, CathAStagetip, Control). The 4 h group has CathCscx, Punch8 and three Punch7 runs (LPS9A, LPSgB, "LPSgAB combined") of undescribed composition. Sample label C appears as both a 4 h run (CathCscx) and a 16 h run (Cath_C). The non-biotin controls (B, B2, B_continued, Bscx, B_3, D) have no stated treatment. An SDRF would need guessed source names, replicate numbers or fraction numbers.

Unblock: a submitter table giving, for each .wiff file, the ribosome preparation, treatment and time, any pooling, and whether runs of one preparation are fractions, clean-up variants or re-injections.

Checked:
- PRIDE record and file list.
- Article text (NCBI efetch; also in the PMC open-data bucket). No run or sample table.
- Supplementary Tables S1-S5: not read (Europe PMC: not open access; PMC page: browser check; Springer: HTTP 503; PMC open-data bucket: no supplement). figshare search by DOI returned nothing.
- All four deposited ProteinPilot group XML files: input .wiff lists per condition group.
- Metadata of all 18 distinct .wiff files: acquisition dates and Analyst sample names (for example 005-008, B2, B3, Sample004) do not identify preparations. The March 2014 runs show samples A-D acquired on 17 March and again on 25 March.
- Control.wiff, PLPSgamma.wiff and LPS_Punch8.wiff have the same byte sizes as the prefixed raw entries (likely duplicate copies; content not compared).

https://www.ebi.ac.uk/pride/archive/projects/PXD003144
