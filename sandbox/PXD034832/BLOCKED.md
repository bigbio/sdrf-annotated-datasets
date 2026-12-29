# PXD034832 - BLOCKED

Reason: no-sample-map - none of the sources read states which sample (fresh, cryopreserved, pooled internal standard, or a mixture/preparative gel) the gel spot behind each deposited file was excised from.
Unblock: the submitter (or the paper's full text/supplement) states which gel and which protein load the picked spots came from, for every spot.

## What the deposit is
2D-DIGE study of rabbit (Oryctolagus cuniculus) spermatozoa, fresh versus cryopreserved. The deposit holds 582 files: 194 Bruker FlexAnalysis/acquisition zips, 194 MGF peak lists and 194 Mascot .dat results, one set per gel spot (spot_<number>_rabbit). Each file is a MALDI-TOF/TOF analysis of one excised spot. The PRIDE protocol says differentially labelled samples and a Cy2 internal standard (equal amounts of all samples) were mixed and run on the same gels, then "spots of interests were excised", without saying from which gel. Spot numbers carry no condition, so assigning a file to fresh or cryopreserved would be invented. A pooled-sample annotation would also need the source gel to be stated.

## Sources checked
- PRIDE project record and full file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD034832
- Europe PMC record of PMID 35964478 (abstract only; not open access, no full text, no supplementary files). The abstract gives fresh and cryopreserved groups but no spot-to-gel statement.
- OpenAlex: closed access, no repository full text reported.
- Publisher (doi.org/10.1016/j.theriogenology.2022.07.018): only a redirect page with a text-and-data-mining reservation; not followed, article not read.
- Institutional repository handle hdl.handle.net/11695/113570: HTTP 403, not retried.
- figshare search by title: no result.
- Deposited files (a subset only): some MGF files, a few .dat files (3 parsed for search settings) and the acquisition parameters of 2 zips (spot_595, spot_1700). The acquisition folders are named "rabbit spermatozoa/automatic run <date>"; the comment fields looked at are empty. No condition or gel is named there.
- The bulk download stopped on an empty server reply for spot_1563_rabbit.dat; it was not requested again and the remaining files were not fetched.

## Notes for a later attempt
- The sibling accession PXD034853 is the extracellular fluid of the same study (a different sample type, not a duplicate).
- Search settings in the 3 parsed .dat files: Mascot, NCBIprot_20191120.fasta with taxonomy "All entries", trypsin, 1 missed cleavage, Carbamidomethyl (C) fixed, Oxidation (M) variable, 100 ppm, 0.7 Da. The PRIDE record instead describes an Oryctolagus cuniculus database created 9 June 2022.
- Acquisition dates seen: 2019-11-30 and 2019-12-01.
