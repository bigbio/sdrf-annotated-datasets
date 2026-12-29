# MSV000071604 — BLOCKED

`MSV000071604` ([archive record](https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?accession=MSV000071604)) is held in `sandbox/MSV000071604/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Two core required/structural SDRF properties cannot be established from any public source without fabrication or depositor confirmation: (1) Run-to-biological-sample identity and experimental design (source name, characteristics[biological replicate], characteristics[pooled sample], characteristics[disease], factor value): MassIVE marks MSV000071604 as 'Dataset with no associated published manuscript' (MS:1002853) with Description/Keywords/Contact all N/A and no deposited sample sheet. Although the 117 RAW files form a 6-fraction x 20-number grid (Sample01-Sample20, missing 3 files) with correlated per-number protein signatures across fraction groups, no public source establishes whether Sample01-Sample20 represent 20 individual mice, pooled sub-cohorts, or aliquots, nor which numbers are APC D580 colon-cancer vs wild-type normal controls (contrasting with Zhang et al. 2008 Genome Biol 9:R93 Table 2 / PeptideAtlas sample 350 PAe000323 'MmPlasma IPAS14 late stage colon cancer vs normal Harvard', which describes pooled acrylamide-labeled IPAS fractions rather than this Oct-Nov 2005 HPCGG carbamidomethyl-C dataset). Publishing distinct biological sources without verified biological-unit independence would fabricate biological sample size under SDRF v2.0.0 section 9.2. (2) Required wet-lab digestion enzyme (comment[cleavage agent details]): ms-proteomics@2.0.0 requires comment[cleavage agent details] with allow_not_available=false (parse_sdrf exits 1 on 'not available'), while 'not applicable' is factually contradicted by the bottom-up digested peptide spectra. No matching sample-preparation protocol exists in any public repository or paper; the 116 deposited X!Tandem pepXML files record only database-search specificity (sample_enzyme='trypsin', [RK]|{P}, which cannot distinguish e.g. Trypsin vs Trypsin+Lys-C) and the 117th run (KHUNGFrac06-16.RAW) lacks even a search export. As confirmed by independent adversarial review, asserting trypsin without a matching digestion protocol is unsupported, making a spec-valid, non-fabricated ms-proteomics@2.0.0 SDRF impossible without depositor clarification. Candidate for sandbox/ pending depositor confirmation.

## Public Sources Checked

- https://massive.ucsd.edu/ProteoSAFe/proxi/v0.1/datasets/MSV000071604
- https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?task=TRANCHE-MSV000071604
- ftp://massive-ftp.ucsd.edu/v01/MSV000071604/71604/102805COLONCANCER_and_NORMALMOUSE_FTMSDATANANOSPRAYOVASTD/ (all 117 RAW headers, 116 MZXML, 116 ForCPAS pepXML and TandemResults_MZXML X!Tandem XML parameter blocks, XTandem_Mouse_1028.txt, readxml1.pl)
- Sibling MassIVE Tranche NCI MMHCC deposits: MSV000071603 (112705-O18-91fractionSCX-MurineNormal-ColonCancer), MSV000071606 (092705-LCQ-3cutSCXCOlonMurine), MSV000071607 (091104-Microspray-2cutSCX-CONA), MSV000071608 (080404-Microspray-2cutSCX)
- https://doi.org/10.1186/gb-2008-9-6-r93 (Zhang et al. 2008 Genome Biology 9:R93, PMC2481425, full text and Table 2)
- https://db.systemsbiology.net/sbeams/cgi/PeptideAtlas/ManageTable.cgi?TABLE_NAME=AT_sample&sample_id=350 (PeptideAtlas PAe000323 MmPlasma IPAS14 late stage colon cancer vs normal Harvard)
- https://doi.org/10.1021/pr060120r (Hung et al. 2006 J Proteome Res, abstract + Supplementary Tables pr060120r_si_001.xls and pr060120r_si_002.xls; 19 mice ApcMin cohort, paywalled full text)
- https://doi.org/10.1158/1940-6207.CAPR-08-0153 (Hung et al. 2009 Cancer Prev Res, PMC2874864, full text; pooled 10+10 acrylamide-labeled IPAS on C57BL/6)
- Europe PMC literature searches for Hung KE, Kucherlapati R, Menon R mouse colon plasma proteomics (2005-2026)
- Web searches for 102805COLONCANCER_and_NORMALMOUSE_FTMSDATANANOSPRAYOVASTD, KhungFrac01, OVASTD, MSV000071604, MSV000071603, MSV000071606, HPCGG, and NCI MMHCC APC D580

## Files

- `sandbox/MSV000071604/BLOCKED.md` — this note
- `sandbox/MSV000071604/MSV000071604.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/MSV000071604/MSV000071604.provenance.json` — local draft artifact, preserved for reference only
- `sandbox/MSV000071604/MSV000071604.sdrf.tsv` — local draft artifact, preserved for reference only
