# PXD084869 — BLOCKED

`PXD084869` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD084869)) is held in `sandbox/PXD084869/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Unresolvable required SDRF v2.0.0 column comment[cleavage agent details] (ms-proteomics@2.0.0 requires a PSI-MS cleavage agent or 'not applicable' and disallows 'not available'). PXD084869 (IPX0019971000) has publication pending (MS:1002858; zero matching publications or preprints found across Europe PMC, PubMed, CrossRef, and web searches), both iProX subprojects (IPX0019971001 and IPX0019971002) have completely empty sample-processing and data-processing protocols, no search parameter files were deposited (only protein-level summary tables all_sample.xls and Proteins_Summary.xlsx), and none of the three Bruker .d raw archives specify the digestion enzyme. Although raw MS1/MS2 spectral slices confirm bottom-up tryptic cleavage products (both C-terminal R and K peptides far above decoys) in all three acquisitions—ruling out 'not applicable' (undigested intact proteins) and single-specificity non-tryptic enzymes—raw spectra cannot distinguish Trypsin alone (MS:1001251) from a Trypsin/Lys-C mixture (MS:1001251 + MS:1001309) across two separate commercial preparations acquired 9 months apart (2025-04-28 gel band on timsTOF Pro 2 s/n 1893751.10696 vs 2026-01-23 FLAG-IP/MS on timsTOF Pro 2 s/n 1875087.10516). Additionally, IPX0019971001 lacks an explicit depositor-documented raw-file-to-column mapping and control preparation chemistry for F_CN vs F_sortase. Approval must remain pending (sandbox candidate) until publication or depositor confirmation.

## Public Sources Checked

- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD084869
- http://www.iprox.org/page/project.html?id=IPX0019971000
- http://www.iprox.org/page/subproject.html?id=IPX0019971001
- http://www.iprox.org/page/subproject.html?id=IPX0019971002
- http://download.iprox.org/IPX0019971000/IPX0019971001/all_sample.xls
- http://download.iprox.org/IPX0019971000/IPX0019971002/Proteins_Summary.xlsx
- http://download.iprox.org/IPX0019971000/IPX0019971001/TIMS-TOF_FPEP260005369-1A_Slot2-3_1_33224.d.zip
- http://download.iprox.org/IPX0019971000/IPX0019971001/TIMS-TOF_FPEP260005370-1A_Slot2-4_1_33225.d.zip
- http://download.iprox.org/IPX0019971000/IPX0019971002/M25134409a_MWY-25-2477-a_DIA_Pro2_Slot2-6_1_18739.d.zip
- Europe PMC search (PXD084869, IPX0019971000, Dubosiella newyorkensis + sortase/HT-29/Ben Wang/Shandong)
- PubMed E-utilities search (Dubosiella + sortase/Wang B/Chen H; Wang Ben + Shandong)
- Web search (PXD084869, IPX0019971000, Dubosiella newyorkensis class C sortase, BO225_02200, A0A1U7NPW0, MWY-25-2477, FPEP260005369, Ben Wang, Huiying Chen)

## Files

- `sandbox/PXD084869/BLOCKED.md` — this note
- `sandbox/PXD084869/PXD084869.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD084869/PXD084869.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/PXD084869/PXD084869.sdrf.tsv` — local draft artifact, preserved for reference only
