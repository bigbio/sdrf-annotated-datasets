# PXD079236 - BLOCKED

PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD079236

Adaptive focused acoustics (AFA) proteomics of mouse macrophages; 12 Thermo .raw files (label-free DDA, Orbitrap Exploris 240). No SDRF was built.

## Reason

1. **Macrophage source not stated in anything read.** PRIDE gives organism *Mus musculus*, cell type "macrophage" and "cell culture". It does not say whether these are primary (bone marrow, peritoneal, ...) or an immortalized or established cell line, nor the strain or line name. `characteristics[organism part]`, the cell-line fields and the choice of the cell-lines template cannot be filled, and the corpus rules do not accept `not available` or `cell culture` for organism part.
2. **Run-name codes are not defined.** The files fall into three groups of four: `Cov_Cov_1Hr_1-4`, `Cov_Cov_O_N_1-4`, `Cov_JAM_1Hr_1-4`. The abstract names single-sample AFA lysis, multiplexed AFA lysis and multiplexed AFA lysis plus digestion, but no source read says which code is which. The PRIDE sample-processing text describes only the conventional probe-sonication workflow, although every run name starts with `Cov`; it is not established that this text applies to the deposited runs.
3. **Replication.** PRIDE says frozen macrophages "were divided into 16 vials" with "four independent replicates" per processing platform. Divided vials do not establish distinct biological samples. The record does not say how many cultures, animals or passages the material came from.

## Sources tried

| source | result |
|---|---|
| PRIDE project record and file list | read; 12 .raw and 3 MaxQuant .ser files; no parameter file, design table or SDRF-relevant sheet; submission type PARTIAL |
| Referenced article, DOI 10.1021/JASMS.6C00223 | not in Europe PMC; publisher page answered HTTP 403; no Crossref or OpenAlex record found |
| bioRxiv preprint, DOI 10.64898/2026.05.26.728044 | abstract read through the bioRxiv API and Europe PMC (PPR1242085); full text, PDF and JATS XML answered HTTP 429 on repeated spaced attempts; Europe PMC full-text request answered HTTP 500; no supplement listed by Europe PMC |
| figshare search by article DOI and title | no record |
| Raw-file headers (first 3 MB of all 12 runs) | instrument, acquisition method, autosampler positions and run order; no sample description |
| `proteinGroups.ser` | downloaded; plain string search found no experiment names |

Not read: `evidence.ser` and `allPeptides.ser` (MaxQuant internal result files).

## What would unblock it

- The preprint full text (https://www.biorxiv.org/content/10.64898/2026.05.26.728044v1) or the published article with its Methods: macrophage origin, strain or line, the definition of the `Cov_Cov_1Hr`, `Cov_Cov_O_N` and `Cov_JAM_1Hr` groups (lysis and digestion device and time), and the origin of the four replicates. A person with browser access can likely settle this.
- Otherwise, the same facts from the submitters.

The duplicate check found no PXD079236 directory in the local repository checkout.

## Facts already established (for a later annotation)

- Organism: *Mus musculus* (PRIDE).
- Instrument: Orbitrap Exploris 240 (PRIDE and raw headers).
- Acquisition: DDA; HCD 30 NCE; 1.6 m/z isolation; MS1 60,000 and MS2 15,000 resolution; FAIMS not installed (method in the header of `..._Cov_JAM_1Hr_1.raw`).
- Search (PRIDE data processing protocol): MaxQuant 2.4.10.0; trypsin, 2 missed cleavages; fixed carbamidomethyl (C); variable oxidation (M) and N-terminal acetylation; 4.5 ppm precursor, 20 ppm fragment; label-free (MaxLFQ).
- Digestion as described for the conventional workflow: LysC-trypsin (see reason 2).
