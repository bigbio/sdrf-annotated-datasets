# PXD038889 — run-to-sample key incomplete

The complete paginated PRIDE manifest has 241 files, including 118 primary `.wiff` runs and 118 matching `.wiff.scan` companions. Filenames contain C, R and S series, with separate SWATH and library acquisitions and repeated injections. The project methods identify manuka honey, clover honey and royal jelly and state that individual samples were acquired in technical triplicate, but the manifest does not unambiguously map every run code to a biological sample, acquisition role and replicate number.

A full SDRF requires that mapping before assigning all 118 runs. The page-0 response contained only 100 files despite `pageSize=1000`; pages 1 and 2 were retrieved to confirm the full inventory.

Sources: [PRIDE project](https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD038889), [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD038889/files?page=0&pageSize=100).
