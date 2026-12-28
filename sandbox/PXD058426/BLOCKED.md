# PXD058426: BLOCKED

Reason: metadata-missing. The host cell material is "immortalized BALB/c macrophage derived from 7-to-10-week-old female mice (provided by Dr. Felix Meissner)". Neither the paper, the PRIDE records of PXD058426 and PXD051800, nor the one earlier paper that Europe PMC full text would serve (mBio 2022, PMC9426421) says which tissue the line comes from. The corpus rules refuse `not available`, `not applicable` and `cell culture` for characteristics[organism part] of a mouse row, and a Cellosaurus entry (CVCL_C0MS, bone marrow macrophage immortalized BALB/c) is only a plausible match that no source confirms. No tissue was guessed.

Unblock: The submitter or the Meissner lab confirms the tissue of origin and identity of the immortalized BALB/c macrophage line (for example bone marrow, Cellosaurus CVCL_C0MS), or a methods source for the line is found. Everything else needed for the SDRF is established (below), so annotation can then be completed.

## Dataset
Klebsiella pneumoniae (Kp52.145 / K52 serotype, FASTA ATCC 700721 proteins) and murine BALB/c macrophages, label-free DDA, Orbitrap Exploris 240, MaxQuant 1.6.0.26 (Trypsin/P, up to 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), MS/MS tolerance 20 ppm FTMS, PSM/protein FDR 1%, LFQ, match between runs, human-free combined Kp + mouse FASTA). 24 RAW files (S22029-Sam-01 ... 24, with 16 deposited as S22029-Sam-16-2nd), plus txt.zip and search.zip. Six conditions in four biological replicates (paper: "Measured in biological quadruplicate").

## Sample-to-file map (established; used if unblocked)
- Sam-01..04 = cell scraping; Sam-05..08 = macrophage only: column headers "LFQ intensity 01-04 Cell scraping / 05-08 Macrophage" in Table S2 and "05-08 Macrophage only / 13-15, 16-2nd Main channel" in Table S3 (supplementary files mmc3, mmc4).
- Sam-13..15 + Sam-16-2nd = chip main channel (Table S3 headers).
- Sam-17..20 = chip side channel and Sam-21..24 = supernatant: Table S1 (mmc2) has columns Cell scraping, Main channel, Side channel, Supernatant without run names; the per-protein values were matched to proteinGroups.txt LFQ means (log2): for 1498 proteins quantified in 3 of 4 replicates in all candidate blocks, Side channel is closest to 17-20 in 1269 and Supernatant to 21-24 in 1266 cases. Independent check: share of LFQ signal from Kp proteins is 90% in 17-20 vs 74% in 21-24, in line with the paper (side channel more bacterial, 77.9% vs 73.4% of identifications).
- Sam-09..12 = K. pneumoniae only, by elimination (the only remaining block; 98% of its LFQ signal is Kp protein, mouse proteins near absent). This is inference, not a printed label.
- File name oddity: the raw headers record original names S22028-Sam-NN; deposited names are S22029-Sam-NN (consistent across all 24 files).

## Checked
- PRIDE records PXD058426 and PXD051800 (PXD051800 is a separate K. pneumoniae supernatant-exposure experiment; not part of this accession).
- Paper PMC13198000 (Cell Rep Methods 2026), STAR Methods, supplementary mmc1-mmc4 (mmc5 video, mmc6 not read).
- txt.zip: parameters.txt, summary.txt, proteinGroups.txt (range read of the zip). search.zip not needed.
- Raw headers (first 256 kB) of all 24 files: Orbitrap Exploris 240; acquisition methods 180 min (Sam-01..04, 13..16) or 120 min (others), HCD30, FT 60k / FT 15k.

## Notes for annotation after unblocking
- Co-culture rows (cell scraping, main channel, side channel, supernatant) contain both organisms; Kp-only is Klebsiella pneumoniae subsp. pneumoniae only; macrophage-only is Mus musculus only. Precursor tolerance is not in parameters.txt.
- Design: factor = sample collection/separation method (6 levels), 4 biological replicates each; replicate numbering within a condition follows file order but is not printed.
