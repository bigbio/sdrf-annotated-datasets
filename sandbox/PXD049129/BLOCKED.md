# PXD049129: not ready for datasets/

The text below is the annotating agent's report.

# PXD049129 - BLOCKED (no SDRF built)

Deposit: human skeletal muscle proteome and phosphoproteome (dia-PASEF), basal and insulin-stimulated, >120 individuals with and without type 2 diabetes; also a myotube phosphoproteome, a DDA library and an AMPK gamma3 pulldown. Runs are .d folders inside zip archives.

Blocker: no run-to-subject map. Zip listings give only running numbers (discovery proteome 154 and phospho 154, validation 91 and 92, myotubes 12, library 48, pulldown 6). SampleInfo.xml of the first two discovery runs holds only the same running number. Subject, group, insulin state, sex and age cannot be assigned to any run.

Sources tried:
- PRIDE record and file list.
- Cell article (10.1016/j.cell.2025.05.005): Europe PMC has the abstract only; cell.com answered 403. Not retried by another route; supplements not obtained.
- Preprint (10.1101/2024.02.06.578994): bioRxiv answered 302 for the full-text page and 429 (error 1015) for XML and PDF. Not worked around.
- Spectronaut .sne files (3-58 GB): a text search of the first 20 MB and last 30 MB of two of them showed no condition labels; the rest was not read.
- figshare and GitHub repository searches: no sample sheet found.

Unblock: the sample key (run number to subject, insulin state and clinical group) from the article supplement or the authors.
