# PXD082920-vid27dc-ip
Status: REVIEW_PENDING_EXTERNAL

Publication: PMID 42788979, DOI 10.1083/jcb.202601189 (PMC13792791)
Organism: Schizosaccharomyces japonicus

| File | Rows | Columns | Raw files | Design |
|---|---|---|---|---|
| PXD082920-vid27-ip.sdrf.tsv | 27 | 30 | xb10500, xb10501, xb10509 | untagged, Vid27 WT, Vid27-G67R, 3 replicates each |
| PXD082920-alx1-ip.sdrf.tsv | 72 | 30 | a24130-a24135 (6 fractions) | untagged, Alx1 WT, Alx1-E308V, 4 replicates each |
| PXD082920-vid27dc-ip.sdrf.tsv | 12 | 30 | a29311, a29312 | untagged, Vid27 delta C, 3 replicates each |

### Evidence
- File to set and fraction: deposited KEY.xlsx.
- Samples and replicate counts: supplementary Table S2 and figure legends; strains and genotypes: Table S3.
- **Channel map: inferred from data, not author-stated.** Neither the paper nor the deposit states it. Each sample column of Table S2 was matched to reporter ions read from the raw files (xb10500, a24130-a24135, a29311), using PSMs from the deposited mzIdentML. In all three sets the columns follow ascending channel order. The method, per-column channel, r, runner-up and the 129N elimination argument are in the comment[label] claim of each evidence manifest.
- Instrument, fragmentation and collision energy: raw headers and scan filters.

### Limitations (please check)
- The channel map is data-derived and not confirmed by the submitter. Best-match r is 0.82-0.96 for sets 1 and 3 and 0.76-0.96 for most of set 2.
- Alx1 WT replicate 2 (129N, low signal) has r=0.33 and is assigned by elimination.
- "Replicates" are recorded as biological replicates; the paper does not qualify the word.
- Alx1 set: the raw files are SPS-MS3 (CID MS2, HCD MS3), not the hrMS2 the paper describes. Fragment mass tolerance is omitted because the paper's 0.03 Da cannot apply to ion-trap MS2.
- Phosphorylation, listed in the paper's search text, is not in the deposited search results and is not annotated.
- Untagged control strain of the Vid27 delta C set is not available.

### Checks
- parse_sdrf validate-sdrf (--use_ols_cache_only): pass for all three; warnings that "immunoprecipitation" is not in pride/efo and that one accession needs a live lookup.
- sdrf-tools structure, rules, reconcile: no findings.
- parse_sdrf convert-openms: converts (warnings on TA for N-term TMTpro; Alx1 set assumes 20 ppm fragment tolerance by default).
- sdrf-tools schema-check and manifest-coverage on each evidence manifest: pass.

Templates: ms-proteomics v2.0.0. Values not available: untagged control strain (vid27dc-ip only).
