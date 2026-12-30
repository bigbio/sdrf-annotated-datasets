# PXD059353 - BLOCKED

**Project:** Host-Switching Mutations in H5 Hemagglutinin Suppress Protein Dynamics at Activation pH (HDX-MS of recombinant H5 HA ectodomains, Expi293F, Synapt G2-Si)
**Publication:** Kephart et al., Nat Commun 2025, PMID 41350454, PMC12783856, doi 10.1038/s41467-025-66926-y (preprint 10.1101/2025.10.06.680362)
**Reason:** the exchange conditions and replicate structure of the hydrogen/deuterium-exchange runs are not fully established by any source read. Missing: the real labelling time per run at pH* 6.1 and 5.8/5.9 (supplementary Table S5), the meaning of the run codes TD, 3p, 30pulse, Pulse and 0s, and any statement of which _01/_02/_03 runs are replicates and of what kind.
**Unblock:** Submitters (or the supplement, Table S5) supply a table of raw file, construct, pH*, labelling time and replicate type.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD059353): 15 zip archives (13 RAW, 1 SEARCH Byonic .byrslt, TD.zip and MSE.zip), submission type PARTIAL, no PTMs, no software listed, organism Homo sapiens (expression host; the proteins are influenza HA)
- Archive contents listed remotely (central directory only): about 140 .raw files named by construct (Indo05, Viet04, Colo22; WT or Mutant), pH, labelling time and _01/_02 suffix, plus 5 MSE and 5 TD runs
- Paper methods (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12783856/fullTextXML): states constructs, nominal times (3 s, 30 s, 3.5 min, 30 min), that low pH times were adjusted per Table S5, that exchanges were done in triplicate while data were collected in duplicate, and that a 3 s pulse control was run at pH* 5.8. File names do not say which runs are exchange replicates, technical injections or controls, and "TD", "3p" and "30pulse" are not defined in the deposit.
- Supplementary files via Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12783856/supplementaryFiles): the download stalled at about 0.25 MB in three attempts (the last with a 400 s limit), so Table S5 could not be read (source-inaccessible). It may be retried later.
- Searches use Byonic on undeuterated MSE data; no deposited search parameters were read, so modifications and tolerances are not established.

This was a screening of the freely readable sources, not a test of the quantitative data.
