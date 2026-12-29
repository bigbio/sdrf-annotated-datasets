# IPX0008689000 (PXD052264) — BLOCKED

- iProX: IPX0008689000 — https://www.iprox.cn/page/project.html?id=IPX0008689000
- ProteomeXchange: PXD052264 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD052264
- Publication: PMID 38982076 / doi:10.1038/s41420-024-02088-y (PMC11233597, open access)

## Status

**BLOCKED — no SDRF generated.** The proteomics is a single TMT 12-plex acquisition whose twelve
channels are not assigned to samples anywhere in the record.

## Dataset

D-2-hydroxyglutarate in U251 glioma cells. Subproject IPX0008689006 holds `raw data.zip` (8.08 GB),
`Peptide groups.xlsx`, `Protein quantitation.xlsx` and a UniProt FASTA. Orbitrap Fusion / Q Exactive HF.

## Why it is blocked

1. **One TMT run, twelve channels, no channel map.** `Protein quantitation.xlsx` and
   `Peptide groups.xlsx` contain a single experiment (`F1`) with TMT channels 126, 127N, 127C, 128N,
   128C, 129N, 129C, 130N, 130C, 131N, 131C and 132N. An SDRF must give one row per channel with the
   sample identity of that channel.
2. **The paper describes only two groups.** The Methods state "U251 cells were treated with either
   DMSO or 500 μM D-2HG for 48 h" and TMT labelling, i.e. two conditions, which cannot fill twelve
   channels; the missing assignment (replicates, additional arms, or fillers) is not stated.
3. **The supplementary does not help.** The published Supplementary (MOESM2 docx) covers LC profiles
   of D-2HG in glioma tissues only; there is no TMT design table.
4. **The raw names are inside the archive.** `raw data.zip` is 8.08 GB and the record lists no member
   names, so no run identifier can be recovered to anchor the design either.

## Sources exhausted

- iProX subproject record and file list
- The two deposited PD outputs (channel list parsed)
- PMC11233597 full text and the Springer supplementary files (MOESM2 docx, MOESM3 pdf)
- PROXI record (instrument, publication)

## What would unblock it

The TMT channel table (which channel is which treatment and replicate), or the MaxQuant/PD
`summary.txt` inside `raw data.zip` together with the sample sheet used for labelling.
