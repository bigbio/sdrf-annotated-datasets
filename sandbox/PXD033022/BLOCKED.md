# PXD033022 annotation blocked

PXD033022 (Mapping glucose uptake, transport and metabolism in the bovine lens; Zahraei et al., Front Physiol 2022, PMID 35711316, PMC9194507, DOI 10.3389/fphys.2022.901407; the paper's Data Availability names PXD033022) is a label-free GeL-C-MS/MS study of one 53 kDa gel band per micro-dissected bovine lens region (central/peripheral/equatorial epithelium, peripheral fibres, central nucleus; pellet and supernatant both run on SDS-PAGE), TripleTOF (PX: 5600; protocol text: 6600), ProteinPilot 5.0, trypsin, iodoacetamide.

The run -> sample map is not available. The deposit has about 55 `.wiff` runs (plus `.wiff.scan`, ProteinPilot `.group.gz`, PeptideSummary `.txt`/`.xlsx`, one `.mzid`/`.mgf`) named only by opaque codes: `C7`, `E7`, `F7`, `G7`, `C8`, `E8`, `F8`, `G8` with an optional `H` suffix, plus dilution/injection text (`2xdil`, `5xdil`, `neat 10ul`, `new gel`, `F.5.1`, `F8w`). Nothing states what the letter, the digit 7/8 or `H` means (lens region, pellet vs supernatant, lens/animal, gel lane or plate position), and `H`/non-`H` and re-injections of the same code appear on several dates. Same-code reruns (e.g. 09Dec20, 10Dec20, 210113, 210114 for E7H) cannot be assigned as technical vs biological replicates.

- **Paper (PMC9194507):** the Methods name the regions and n = 6 lenses but give no sample/run table; Fig. 4 legend defines CE, PE, EE, PF only; no file codes appear anywhere; the only supplement is `DataSheet1.docx` (not checked for a key).
- **PRIDE record / PX record:** protocols have no key; sample attributes are only organism (Bos taurus) and organ part (lens); publication shown as "pending" in PX but PRIDE lists the paper.
- **Deposited files:** `PeptideSummary` and `.group` ProteinPilot outputs could not be opened (FTP and the PRIDE file viewer timed out/refused); even so, ProteinPilot spectrum file names would repeat the opaque code, not decode it.

Search parameters are recoverable from the protocol (trypsin; iodoacetamide Cys alkylation; ProteinPilot Thorough ID), but with no code -> region/fraction/lens key any per-run `organism part`/`cell type`/replicate value would be invented.

**Evidence checked:** PX PROXI record (full file list); PRIDE v3 `projects/PXD033022` and `files/all` (every entry carries PXD033022); PMC9194507 full text via WebFetch.

**To unblock:** the authors' key for the codes C/E/F/G x 7/8 x H (e.g. `DataSheet1.docx` if it contains it, or a deposited sample sheet), including which injections are repeats of the same gel band. A coarse fallback (all runs `organism part = lens`, Bos taurus, region `not available`) would be valid but nearly uninformative.
