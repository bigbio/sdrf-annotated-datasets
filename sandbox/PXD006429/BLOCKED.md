# PXD006429 - PPT1 interactome in mouse brain lysates (GFP-PPT1 pull-down)

Status: BLOCKED. No SDRF was written.

## Reason
The PRIDE record holds no vendor raw files. Its 192 files are 48 `.mzML.gz` (listed under category RAW, but ProteoWizard conversions per the data processing protocol), 48 `.mgf`, 48 `.pride.mgf.gz` and 48 `.pride.xml.gz`. `comment[data file]` must name vendor raw files, not converted or peak-list files.

## Sources checked
PRIDE project record; PRIDE `files/all` (no `.raw`, `.zip` or `.rar` entry); the paper (Sapir et al. 2019, doi:10.3389/fncel.2019.00092), searched for data-availability and raw-file statements.

## What would unblock
The submitters deposit the Thermo `.raw` files of the 48 runs (or give a public location for them), or a maintainer decides that the mzML files are acceptable as data files. The design is otherwise readable from the run names (16 samples, GFP and GFP-PPT1 halves of each brain, gel slices 1, 2 and 5); it has not been verified.
