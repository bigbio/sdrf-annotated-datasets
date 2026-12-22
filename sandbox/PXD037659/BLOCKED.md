# PXD037659 annotation blocked

PXD037659 (Arabidopsis thaliana crude mitochondrial pellets, a custom PPR protein cleaving atp1 mRNA; Int J Mol Sci 2023, PMID 37686040, PMC10487680, DOI 10.3390/ijms241713233) is label-free DDA. It has 23 deposited RAW files plus `andromeda.zip` (7.1 GB) and `checksum.txt`. The paper cites PXD037659 in its Data Availability Statement, so the link is correct.

Deposited vs annotatable: the 23 RAW files fall into six name groups: `col1-4` (4), `atp191-194` (4), `atp871-874` (4), `atp1161-1164` (4), `r2f51-54` (4) and `2801-2803` (3). Only two groups can be tied to a sample from stated evidence, and neither tie is complete.
- **Paper:** Methods 4.7 says only that crude mitochondrial pellets from "3-week-old WT and transformant #280 seedlings" were analysed on a "Thermo Exploris 480" by DDA. It names no other line, no digestion enzyme, no search software, no modifications and no replicate count. Figure 9 compares WT/#280 only.
- **File-name key:** `col` (Col-0 WT) and `280` (transformant #280) are plausible, but that mapping is INFERRED from names. The groups `atp19`, `atp87`, `atp116` and `r2f5` (the last perhaps an RPF2 line) are not mentioned in the paper, so their genotype is unknown. Four of six groups (16 of 23 runs) have no defensible sample identity.
- **Instrument conflict:** PX record says Q Exactive HF; the paper says Exploris 480. RAW headers were not read, so it is unresolved.
- **Search parameters:** only available inside `andromeda.zip` (MaxQuant outputs, 7.1 GB), which could not be range-read from this environment. PX modifications list (acetylated, monohydroxylated, iodoacetamide-derivatized residue) is not authoritative. Enzyme is unstated.

**Evidence checked:** PX PROXI record (`resultType=full`), PRIDE FTP directory listing (23 RAW, sizes 1.1-1.2 GB), Europe PMC record and full-text XML of PMC10487680 (Methods 4.7, Data Availability, Figure 9 caption). The PRIDE FTP `checksum.txt` and `andromeda.zip` contents were not opened.

**To unblock:** (1) the authors' key from file-name code to line (atp19, atp87, atp116, r2f5, 280, col) and replicate structure; (2) MaxQuant `mqpar.xml`/`parameters.txt` from `andromeda.zip` (range-read of the zip central directory) for enzyme and modifications; (3) Thermo RAW header for the instrument.

## Review status
pending
