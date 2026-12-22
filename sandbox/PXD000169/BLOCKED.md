# PXD000169 annotation blocked

PXD000169 (honeybee sperm proteome by MudPIT and 2D PAGE, Zareie et al., J Proteome Res 2013, PMID 24127784) deposits no vendor raw files. The deposit is peak lists and search outputs only, so there is no valid `comment[data file]` value and no defensible SDRF can be emitted.

What is deposited (PRIDE FTP `2020/01/PXD000169/`, plus the ProteomeXchange PROXI record):
- 384 converted `BSP_P1_000001` to `BSP_P4_000384.D.mzML` files. The `.D` stem suggests Agilent Q-TOF originals; PX labels them "Associated raw file URI", but they are mzML peak lists.
- 384 Mascot `.dat` search outputs (`14073748835536878.dat` onward; `README.txt` is only a file-mapping table).
- `BSB_MudPit.mzXML` (merged peak list) with `BSB_MudPit.dat`, `.omx` and `.tandem` search outputs.
- No `.D`, `.raw` or `.wiff` vendor files. No 2D-PAGE (6330 ion-trap) spectra or search files are deposited at all.

Why blocked:
- Vendor raw only: the campaign invariant is that `comment[data file]` holds vendor raw files, never peak lists (`.mzML`, `.mzXML`). Peak-list references validate but break reprocessing.
- Sample structure is also unresolved. The paper pools the semen samples into one sperm sample. The mapping of 384 plate-well files (P1 to P4) to SCX fractions is not documented in any deposited metadata file.
- The 2D-PAGE arm has no deposited runs, so it cannot be annotated.

Evidence checked: PROXI record `datasets/PXD000169?resultType=full` (title, description, instruments 6510 Q-TOF and 6330 ion trap, species Apis mellifera, modifications); the full FTP directory listing; `README.txt`. The paper full text was not read (Europe PMC lookup was rate limited), so the PX-linked publication was not confirmed to cite PXD000169.

To unblock: the original Agilent `.D` raw data, or an explicit decision from the curators to accept converted mzML as the data-file entries together with a plate-well to fraction key from the authors. Even then the annotation would be one pooled sample of Apis mellifera sperm (organism part: sperm), roughly 384 MudPIT fractions on the Agilent 6510 Q-TOF, Mascot search with trypsin, 1 missed cleavage, deamidation (N/Q) and oxidation (M) variable. Carbamidomethyl is stated fixed only for the 2D-PAGE arm, not the MudPIT arm.
