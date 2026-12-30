# PXD074241 - BLOCKED (file-to-preparation map and search settings not established)

Dataset: "Venom proteome of the termite-eating spider Ammoxenus amphalodes" (PRIDE, Bruker impact II Q-TOF, ProteinPilot/Paragon search, Ammoxenus amphalodes NCBITaxon:1688437).
Paper: Michalek et al., Insect Biochem Mol Biol 2026 (PMID 42025701, DOI 10.1016/j.ibmb.2026.104563). Not in Europe PMC, full text paywalled.

Reason: the deposit has three runs of one pooled venom, but which preparation each run is cannot be established from public open sources.
Unblock: the submitter or the paper supplies the run to preparation map (protein concentrate tryptic digest, reduced/alkylated peptidome, untreated peptidome) and the ProteinPilot search parameters (variable modifications, tolerances); or the full text becomes accessible.

## Established
- One pooled venom sample (about 0.58 uL, electrically milked, 3 males, 14 females, 7 juveniles collected; PRIDE sample protocol). Organism Ammoxenus amphalodes, venom, trypsin (protein concentrate only), DTT / iodoacetamide, Ultimate 3000 RSLCnano - Bruker impact II, data-dependent, 65 min gradient.
- Files (raw-equivalent .xml/.mgf plus ProteinPilot .group and summaries): 4137_QTOF1_65IS_FASP_GE8_01_56402, ..._lowmass_dT_GE7_01_56407, ..._lowmass_nodig_GE6_01_56412.
- The protocol describes three preparations (protein concentrate digested; peptidome reduced and alkylated; peptidome untreated). FASP is clearly the protein concentrate (tryptic, 76% of peptides end in K/R). The meaning of "dT" and "nodig" is not stated anywhere; "nodig" peptide summaries contain carbamidomethyl-Cys although the protocol says that half was untreated, and "dT" shows partly tryptic peptides although the peptidome was not digested. Mapping them would be guessing.
- Search parameters are not available in readable form: the .group files are binary, the summaries show a wide Paragon biological-modification search, the observed precursor error is about 1-5 ppm but the configured tolerance is not stated.
- There is no biological replicate or factor design; it is a single pooled sample.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD074241
- https://pubmed.ncbi.nlm.nih.gov/42025701
- https://doi.org/10.1016/j.ibmb.2026.104563
- Related protocol (same lab): https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9751281/fullTextXML
