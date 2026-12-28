# PXD010647: blocked

Reason: no-channel-map. The deposit is a TMT6plex study (18 runs in 6 MaxQuant experiments) and no accessible public source says which exposure sample is in which TMT channel of which experiment.

Unblock: The submitters (or the paper's methods / Supporting Information) give, for each of the six experiments TMT1-TMT6, the sample in each channel 126-131 (treatment, concentration, exposure time, biological replicate, any pooled reference), and say what the runs without suffix and the EL1 and EL2 runs are (for example elution fractions or re-injections).

## Public sources checked
- PRIDE project record and complete file list (18 RAW, MaxQuant_Output.zip): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD010647
- MaxQuant_Output.zip: member list; parameters.txt, summary.txt, tables.pdf (MaxQuant column documentation only), headers of evidence.txt and proteinGroups.txt. No experimental design or channel annotation; reporter columns are numbered 0-5.
- Raw file headers of the TMT1 and TMT6_EL2 runs: method settings only, no sample information.
- Publication PMID 30095222, DOI 10.1002/pmic.201800091: closed access, not in Europe PMC; abstract only. The publisher page and the Aarhus University repository page returned HTTP 403, so the Supporting Information was not read. OpenAlex lists no open copy.
- One web search for the design and channel assignment: nothing further.

## Established from the deposit
- Organism Enchytraeus crypticus (NCBITaxon:913645), whole body; exposures to CuO nanomaterial and CuCl2 (PRIDE record).
- Q Exactive; HCD, NCE 29; MS1 450-2000 m/z; 140 min method.
- MaxQuant 1.5.2.8: Trypsin/P, 2 missed cleavages; fixed Carbamidomethyl (C); variable Oxidation (M) and Acetyl (Protein N-term); FTMS MS/MS tolerance 20 ppm; reporter ion MS2. The PRIDE record also lists deamidation, which the deposited search did not include.
