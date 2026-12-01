# PXD003202 annotation blocked

PXD003202 (Aiptasia pulchella whole-animal proteome, symbiotic vs aposymbiotic, Oakley et al., Cell Microbiol 2016, PMID 26716757, DOI 10.1111/cmi.12564, Victoria University of Wellington) is label-free LC-ESI-MS/MS. The PX record lists 25 vendor RAW files: `AvS_A1..A5, A7` and `AvS_S1..S7`, each in a plain-named and a timestamp-named copy (e.g. `AvS_S6.raw` 422,511,775 B vs `AvS_S6_150308082255.raw` 409,508,678 B), plus `.mzid`, `.msf`, MGF and one FASTA. The 25 count is from the PX proxi file list; PRIDE `files/all` was read only to 44k of 116k characters.

No defensible run -> sample key exists in the evidence reachable:
- **Group meaning:** `A` = aposymbiotic and `S` = symbiotic is only a guess from the prefix "AvS" and the abstract; no source states it.
- **Plain vs timestamped RAW pairs:** the files differ in size, so they are distinct runs. Whether they are technical re-injections, different fractions or different animals is unknown, as is what numbers 1-7 denote (A6 is absent, S3 is "S3v2").
- **Paper Methods:** Wiley, not in PMC, so animal numbers, pooling, fractionation, instrument model and digestion/alkylation reagents could not be read.
- **PX/PRIDE fields:** protocol text only says "whole animal tissue, symbionts removed", sodium deoxycholate buffer (Leon et al. 2013), SEQUEST HT/PD 1.4.1.14, trypsin, carbamidomethyl C fixed, oxidation M and N-terminal carbamylation variable, 10 ppm / 0.6 Da. Instrument is only "LTQ Orbitrap" (PX field, not checked against RAW headers).
- **Deposited searches:** `.msf` files are ~170 MB each; their sample/study labels were not read (no range access here). They might carry a group label.

**Evidence checked:** PX proxi record; PRIDE v3 project record and (partial) `files/all`; PubMed abstract. The PRIDE FTP directory and Europe PMC timed out.

**To unblock:** the paper Methods/supplement (or authors) giving what A1-A7 and S1-S7 and the duplicate-named files are, plus RAW header or `.msf` check of the instrument. With that, a label-free 25-row SDRF (organism Aiptasia pulchella, NCBITaxon 12924, whole body) is straightforward.
