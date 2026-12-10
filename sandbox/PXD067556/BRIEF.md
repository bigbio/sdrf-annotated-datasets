# PXD067556 SDRF annotation report

## Study
Trigger Factor in Burkholderia pseudomallei is essential for key virulence determinants including host cell internalisation, cytotoxicity, motility and stress resistance (PRIDE, submitter N. Scott, Univ. Melbourne; lab head M. Sarkar-Tyson, UWA). Publication pending in the PX record; no paper text read (a web search found only a Telethon Kids report listing; its page could not be fetched).

## Scope, evidence and decisions
sandbox: 8 rows (8 timsTOF .d.zip x label-free), 20 columns, template ms-proteomics v1.1.0 only.

Deposited (PRIDE FTP listing, re-derived): 8 x `20203030_Nsco_DDA_PASF_BP_{WT|delta_tig}_B{1-4}_<well>_1_<n>.d.zip` plus Maxquant_search.zip (1.5 GB, not opened). Annotated: all 8 runs (reconciled 8/8). comment[data file] is the .d name without .zip.
- Condition (WT vs delta_tig, i.e. tig deletion = BPSL1402 trigger factor) and B1-B4 come from file names (STATED by name only). B1-B4 as biological replicates is INFERRED.
- Organism B. pseudomallei (PX species K96243, NCBITaxon:272560 in PX; SDRF uses species-level NCBITaxon:28450 label "Burkholderia pseudomallei", verified live in OLS); strain K96243 carried in characteristics[strain or breed] together with the genotype, because genotype is licensed only by clinical-metadata. Factor value = strain or breed.
- Instrument timsTOF Pro (MS:1003005) from the PX record only; .d analysis.tdf not inspected. DDA from file names ("DDA") and PX record.
- Cleavage agent Trypsin is INFERRED (no source read); no search settings read.

## Values left not available / not applicable
- organism part: not available (culture/lysate; paper not read). disease: not applicable.
- No comment[modification parameters], tolerances, reduction/alkylation, collision energy, dissociation, growth condition: not recorded because the MaxQuant output (Maxquant_search.zip, 1.5 GB zip; shell has no network and no range-read tool) and the paper were not accessible. These need mqpar.xml/parameters.txt from that zip.
- Fractionation: none stated; fraction identifier 1.

## Conflicts
None found. PX title/description consistent with file names.

## Review status
pending
