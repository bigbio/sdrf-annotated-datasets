# PXD022587: BLOCKED (TMT11 channel-to-sample map incomplete)

Surveyance of chaperone-client interactions via thiol labelling (TPE-MI).
Cox et al., Nat Commun 2022, PMID 35422070, PMCID PMC9010426, doi 10.1038/s41467-022-29661-2.
No SDRF was written.

## Reason

Each of the 16 raw files is a TMT 11-plex, and signal is present beyond channels 1-4.
The public record gives the sample condition for channels 1-4 only. Channels 5-11 have no
stated ATP or native/denatured state, and the pooled control channel is not identified.

## What is established

- Design of the files. `txt/summary.txt` of the deposited `txt.zip` maps 200706_DC295-298 to
  Heat-A_1-4, 200706_DC299-302 to Urea-A_1-4, 200727_DC0295-0298 to Heat-B_1-4 and
  200727_DC299-302 to Urea-B_1-4. The search output writes DC295-298 where the deposited
  200727 names have DC0295-0298.
- Supplementary Data 3 describes each worksheet as a technical replicate (A, B) of four
  biological replicates (1-4).
- Channels 1-4 = Native+ATP, Denatured+ATP, Native-ATP, Denatured-ATP. The intensities in the
  Supplementary Data 3 columns equal the corrected reporter intensities 1-4 of the matching
  MaxQuant experiment in `txt/evidence.txt`. The author code
  (Zenodo 10.5281/zenodo.4287766, `recombinant_client_binding/4_native_normalisation.py`)
  normalises channel 2 to 1 and channel 4 to 3 (denatured/native).
- Species and proteins: recombinant human HSPA8 (P11142) and DNAJB1 (P25685), pig heart MDH2
  (P00346).
- Deposited search (`txt/parameters.txt`, `txt/summary.txt`): MaxQuant 1.6.14.0, Trypsin/P,
  2 missed cleavages, NHS-alkylation fixed, Oxidation (M) and protein N-terminal acetyl
  variable, FTMS MS/MS tolerance 20 ppm.

## What is missing or conflicting

1. `recombinant_client_binding/2_peptide_normalisation.py` gives only protein proportions per
   channel: 1-4 HSPA8+MDH2+DNAJB1 (2:5:1); 5-6 HSPA8+MDH2 (2:5); 7-8 HSPA8+DNAJB1 (2:1);
   9-11 HSPA8 only. It gives no ATP or denaturation state for channels 5-10.
2. The Methods state that a pooled control sample was added to each biological replicate.
   No source says which channel it is. The code scales channel 11 like the HSPA8-only
   channels 9-10.
3. The reporter signal does not fit those proportions. In the plexes inspected, HSPA8 summed
   reporter intensity in channels 1-6 is far below that in channels 7-11 (Heat-A_1, millions:
   channels 1-4 = 4.5, 2.6, 7.1, 35.8; channel 7 = 672.9), although the code and Methods put
   HSPA8 in every channel. This may be a preparation effect or a channel order different from
   the one in the code. It cannot be settled from the public files.
4. Methods give MaxQuant 1.6.3.4, a Mus musculus database and one missed cleavage for the
   general search; the deposited search used 1.6.14.0, a three-protein human/pig FASTA and
   two missed cleavages. The deposited output would be followed.

## Sources tried

- PRIDE project record and file list.
- Europe PMC full text and supplementary files (one request returned HTTP 500, a later one
  succeeded): Supplementary Information, peer review file, Supplementary Data 1-4, source data.
- Deposited `txt.zip`: summary, parameters, peptides, proteinGroups, evidence. It has no
  experimental design or sample sheet.
- Zenodo code releases v1.0, v1.1 and in-press; Zenodo data record 10.5281/zenodo.4280620
  (`recombinant_client_assay.zip` holds MaxQuant `txt` output only).
- Raw-file headers were not read; they are not expected to carry a channel layout.

## What would unblock it

The authors' TMT11 layout for this assay (Heat and Urea sets): for each of channels 126 to
131C, the protein mixture, ATP state, native or denatured state and which channel is the pool,
with confirmation that channels 1-4 are 126, 127N, 127C and 128N as above and an explanation of
the low HSPA8 signal there. Contact: the corresponding author of the paper.
