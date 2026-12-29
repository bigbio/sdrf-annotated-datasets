# PXD079562: held (replicate design not established)

## Reason
The three deposited intact-protein LC-MS runs of purified QatBCD are drafted here as one source,
biological replicate 1, technical replicates 1-3. No source supports that structure:

- The Methods state that all experiments were independently repeated three times, but nothing maps
  the three files to those repeats or says whether they are new preparations or repeat injections.
- The peer review file says the intact analysis was repeated using a higher-purity preparation, so
  the study had more than one preparation.
- F887-889-20 was acquired on 29 April 2026 (vial 2:E,6, 0.1 uL, different calibration); the other
  two runs on 1 June 2026 (vials 1:A,3 and 1:A,4, 0.2 uL).
- All three runs show the same two masses, which supports the same construct, not the same
  preparation.

An independent agent review returned FAIL on this point. The evidence manifest also omits the six
deposited deconvolution text files and the peer review statement; `M.txt` matches the stored
spectrum of run F887-889-20 and the masses in Supplementary Fig. 9a.

## What would unblock it
A statement from the submitters (or another source) linking each raw file to a preparation and
repeat. Alternatively, a maintainer decision to accept repeated runs of one purified material.

## Note
PXD079571 is the peptide-level experiment of the same paper, not a duplicate.

## The later `datasets/` file (added by #9681, removed again here)

A second SDRF for this accession was added to `datasets/`. These cells contradicted the deposit or the paper:

| Column | It said | Source says |
|---|---|---|
| instrument | Q-Tof Ultima | SYNAPT G2-Si (`_HEADER.TXT` of all three raw archives, PRIDE sample protocol, paper Methods) |
| acquisition method | data-dependent | MS1 only (`_extern.inf`: one TOF MS function, no MS/MS) |
| cleavage agent | chymotrypsin | none for intact protein; chymotrypsin belongs to the peptide analysis, PXD079571 |
| fraction identifier | 887 | no fractionation described; 887 is part of the file name |

Its three source names (`run_0001` to `run_0003`) also asserted three distinct samples, which no source states.
The draft in this folder does not have these four errors.
