# PXD002957: blocked, iTRAQ channel-to-sample map not found

Study: MTA / MTAP in SK-Hep1 and SK-Hep1+ liver cells (doi:10.1074/mcp.M115.055772, PMID 26819315, PMC4858935).

## What the deposit shows
- Six iTRAQ fractions (`iTRAQ_Fraction_1.wiff` to `_6.wiff`, each with `.wiff.scan`) and two anti-methyl-arginine
  IP runs (`FC_140526_recIpSK.wiff`, `FC_140527_ipTFX.wiff`).
- `iTRAQ_ProteinSummary.txt` and `iTRAQ_PeptideSummary.txt` report all eight 8plex reporters
  (113-119, 121), for two cell lines.
- Mascot exports F002515.xml (`Emi_ipSK`) and F002516.xml (`Emi_ipTFX`): trypsin, up to 4 missed cleavages,
  Carbamidomethyl (C) fixed, Oxidation (M) and Methyl (R) variable, 10 ppm / 0.2 Da.

## What is missing
No source read says which reporter channels carry SK-Hep1 and which carry SK-Hep1+, or how the eight channels
split into replicates. Reporter ratios were not used to guess it.

## Tried
- PRIDE record and file list.
- ProteinPilot result `FC_140411_iTRAQ.xml` (searched for sample names and channel aliases; none found) and the
  protein summary headers (ratios to 113 only).
- Europe PMC abstract. Full text and supplement: `fullTextXML` HTTP 500, `supplementaryFiles` HTTP 503; no copy in
  the PMC open-access bucket; doi.org, europepmc.org and PMC pages are not allowed by the session network settings.

## To unblock
The Methods (iTRAQ labelling) or supplement of the paper, or a statement from the submitter, giving the channel
map. The two IP runs would also need confirmation that "TFX" means the SK-Hep1+ (MTAP-transfected) cells.
