# PXD061601 - BLOCKED (TMT channel map not established)

Dataset: MoSAIC multi-PTM workflow on basal-like and luminal breast cancer PDX tumours (PRIDE, Orbitrap Fusion Lumos; 106 raw files).

Reason: The independent review failed the TMT DDA SDRF (PXD061601.sdrf.tsv). No public source states the channel map of the CPTAC-workflow runs, and four channels of the individual-PTM phospho and glyco runs are nearly empty but assigned to samples. The label-free DIA SDRF (PXD061601-dia.sdrf.tsv) passed review; the TMT SDRF did not.

Unblock: The authors state the channel-to-sample map of the CPTAC workflow and what was loaded in TMT127N, 128N, 129N and 130C of the individual-PTM phospho and glyco sets.

## What is established
- PXD061601.sdrf.tsv: 836 rows over 76 raw files (MoSAIC, CPTAC workflow, individual PTM analysis). Draft, review verdict FAIL.
- PXD061601-dia.sdrf.tsv: 30 rows over 30 raw files. Review verdict PASS with minor findings.
- One PDX lysate per subtype; 6 basal and 5 luminal aliquots, technical replicates.
- The paper gives one TMT11 map: basal 126, 127N, 127C, 128N, 128C, 129N; luminal 129C, 130N, 130C, 131N, 131C.

## Why blocked
- CPTAC workflow (264 rows): the deposited result tables split the reporter channels into alternating groups (basal 126, 127C, 128C, 129C, 130C, 131C; luminal 127N, 128N, 129N, 130N, 131), which does not fit the paper's map. The draft SDRF holds this map, inferred from reporter intensities; it is not stated by any source. The map is deliberately not repaired.
- Individual PTM phospho and glyco sets (96 rows): TMT127N, 128N, 129N and 130C carry almost no signal.

## Minor review findings
- Source naming and the technical replicate index for aliquots; two Ubi result-table digests in the evidence manifest did not reproduce.
- DIA: K-acetyl and K-GG declared variable against the Methods without a recorded conflict; pairing of replicate numbers across enrichments is assumed; scan window columns are absent.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD061601
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/02/PXD061601/
- https://doi.org/10.1016/j.mcpro.2025.101502 (PMID 41453614, PMC12887801)
