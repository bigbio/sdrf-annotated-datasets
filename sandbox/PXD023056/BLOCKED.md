# PXD023056: draft, review not passed

Cysteine labeling in HEK293T lysates (22 runs, Figure 1 of PMC8942723). The run list (SI Table S7), the acquisition
values and the precursor tolerance were confirmed, but two independent reviews failed, so the file is a draft.

**Open important finding**

- `comment[fragment mass tolerance]`: the draft gives 600 ppm (SI, PRIDE). The deposited pepXML files give 400 ppm, and
  300 ppm for SY33-9, SY33-10, SY33-11 and SY33-12. MSFragger ran with `calibrate_mass = 2`, so these may be optimised values,
  but no deposited file shows 600 ppm. A curator has to decide.

**Open minor findings**

- Rows 1-10: the condition rests on SI Table S7 only, the numbers 1 and 2 in rows 1-8 on the file order.
- "DTT before" in rows 1-8 is inferred from Table S7 and the figure legends and belongs under uncertainties.
- `characteristics[disease]`: PRIDE says "Disease free"; `normal` may fit better than `not available`.
- FAIMS voltages (-35, -45, -55 V) could go into `comment[faims compensation voltage]`.
- `characteristics[culture medium]` is missing; the SI gives DMEM.
- Probe masses should have five decimals (406.21509; 80.0626 is all the sources give).

**Also undecided:** rows 3-4 are 0.2 mM in Table S1 and the figure legend, but 1 mM in Table S7.
