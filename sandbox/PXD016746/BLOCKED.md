# PXD016746 annotation blocked

PXD016746 (Arabidopsis thaliana Col-0 wild type vs CRISPR-Cas9 clpp2-1 / clpp2-2 knockouts, isolated mitochondria from 2-week-old hydroponic seedlings; Petereit et al., Plant Physiol 2020, PMID 32571844, PMC7479914, DOI 10.1104/pp.20.00136) is a label-free DDA study on an Orbitrap Fusion (self-packed C18, 30 min gradient), searched with MaxQuant 1.6.7.0. The paper cites PXD016746 in its "Quantitative Untargeted MS" Methods section.

The run -> sample map is not available:
- **Deposited files (FTP listing, re-derived):** 29 RAW files: `jacob01`-`jacob25` (25), `jacob16_20181214165749.raw` (a second, re-acquired jacob16) and 3 `blank_*` runs. Plus `MaxQuanttxtfiles.zip` (96 MB), `andromeda.zip` (1.3 GB) and `README.txt`. README maps no RAW file to a sample. The PX record lists 29 RAW too; jacob16 vs jacob16_2018... duplicates are unexplained.
- **Paper:** says untargeted MS was done on soluble and membrane fractions of mitochondria (200 ug lysed by freeze-thaw, supernatant = soluble, pellet = membrane), on WT, clpp2-1 and clpp2-2, and that one WT and one clpp2-2 sample were removed as outliers after PCA. It gives no replicate number, no fraction count and no file-name key; Supplemental Table S2 (not reachable) holds only protein abundance changes. The "jacobNN" names appear nowhere in the text.
- **Genotype x fraction x replicate for 25 runs cannot be derived** from the names. 25 is not a clean multiple of the 3 genotypes x 2 fractions design, so any assignment would be a guess.
- **MaxQuant txt zip:** the experimental design / summary.txt would carry the key, but it is a ZIP the cloud browser cannot open (no network from the shell, download not permitted/untested), so it was not read.
- Blank runs have no sample (would be excluded or marked blank anyway).

Evidence checked: PX PROXI record (resultType=full), PRIDE FTP listing and README.txt, PMC7479914 full Methods (via cloud browser); Europe PMC was returning 503 and PRIDE API was not tried.

**To unblock:** read `experimentalDesignTemplate.txt` / `summary.txt` / `parameters.txt` (and `mqpar` if present) inside `MaxQuanttxtfiles.zip` (e.g. HTTP-range the zip central directory), or obtain the jacob01-25 key from the authors. The same file also gives the true search modifications (carbamidomethyl, oxidation, N-term acetyl expected, unverified).

## Review status
pending
