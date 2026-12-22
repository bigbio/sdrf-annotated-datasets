# BLOCKED: IPX0015701000 — no digestion protocol and duplicate EV runs

No SDRF is provided. The FAM134B/EV comparison is split across two subprojects with an unexplained duplicate.

## What the deposit contains

- Subproject 1: `FAM134B-BPI_32141_ASFV_3.raw` and `EV-BPI_32141_ASFV_1.raw` (Orbitrap Fusion).
- Subproject 2: `EV-BPI_32141_ASFV_1.raw` again plus `32141.rar` (Orbitrap Fusion).
- Protocol: HEK293T cells transfected with FAM134B-2 or vector, IP/MS; the data protocol is only 'identify mass spectrometry results according to standard analytical procedures'.
- No enzyme, modifications or search tolerances; the EV run appears twice.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`, and the duplicated EV run plus archive prevent a clean one-row-per-run mapping.

## Unblock

The digestion/search protocol and a de-duplicated per-run sample list.
