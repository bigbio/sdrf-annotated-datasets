# PXD000326 — BLOCKED

`PXD000326` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD000326)) is held in `sandbox/PXD000326/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD000326 is an iTRAQ 8-plex bottom-up proteomics experiment (Enterococcus faecium spaceflight mutant LCT-EF258 versus ground control LCT-EF90; 24 TripleTOF 5600 .wiff runs = 8 SCX fractions × 3 plex replicates in exp1.xml/exp2.xml/exp3.xml). ProteinPilot marks reporters 113, 114, 115, 117, 118 and 119 as used and 116 and 121 as unused in every search, but every QUANT_LABEL_SETTING is type="Not Used" with no sample name. The manuscript (PMC3879163), supplementary S1 (genomics only), PRIDE project text, and the ProteinPilot protein-group/bias sections do not map any reporter to LCT-EF258 or LCT-EF90. A channel-to-sample map cannot be invented. Automatic pairwise BIAS coefficients (bias_type=Auto) among IT113/IT114/IT115/IT117/IT118/IT119 are normalization factors, not biological assignments. PRIDE's organism dropdown (Enterococcus faecalis, NEWT:1351) and its free-text alkylation (Iodoacetic acid) disagree with the paper (E. faecium) and the search XML (Iodoacetamide / fixed Carbamidomethyl); those conflicts are recorded here and were not used to fill an SDRF.

## Public Sources Checked

- Community repository: GitHub bigbio/sdrf-annotated-datasets/contents/datasets/PXD000326 returned HTTP 404 (no existing SDRF).
- PRIDE project record prefetched/pride.json: title and keywords say Enterococcus faecium; organisms dropdown is Enterococcus faecalis (NEWT:1351); instruments TripleTOF 5600 (MS:1000932); projectDescription says three iTRAQ8plex replicates, Cys. Alkylation Iodoacetic acid, Digestion Trypsin, ID Focus Biological modifications, Search Effort Thorough, local FDR 5%. sampleProcessingProtocol and dataProcessingProtocol are Not available. No channel table.
- Deposited file list prefetched/files.json: 24 acquisition files 20120411_shichangqiujun{1-8}-{1-3}.wiff, 24 .wiff.scan sidecars (binary index, not a sample sheet), and exp1.xml, exp2.xml, exp3.xml. No mqpar, sample sheet, or peptide-summary table.
- ProteinPilot exp1.xml (local prefix plus remote tail; full size 2431181331 bytes), exp2.xml (2413166804 bytes) and exp3.xml (2402228947 bytes): UI_SAMPLE_TYPE iTRAQ 8plex (Peptide Labeled); UI_CYS_ALKYLATION Iodoacetamide; UI_DIGESTION Trypsin; UI_INSTRUMENT TripleTOF 5600; UI_ID_FOCUS Biological modifications; UI_SEARCH_EFFORT Thorough; fixed mods iTRAQ8plex on Lysine, Terminal iTRAQ8plex on PepNTerm, Carbamidomethyl on Cysteine; MS tolerance 0.05 Da and MS/MS tolerance 0.1 Da. QUANT_LABEL used=true for 113, 114, 115, 117, 118, 119 and used=false for 116 and 121 in every search. All 368 exp1 QUANT_LABEL_SETTING type values are Not Used. exp1 contains only *-1.wiff, exp2 only *-2.wiff, exp3 only *-3.wiff. No EF258/EF90/mutant/control sample strings. Closing BIAS elements are bias_type=Auto pairwise coefficients among the six used reporters. Protein accessions LCT-EF90GL* and LCT-EF128GL* are FASTA identifiers, not channels.
- Manuscript PMC3879163 / PMID 24373636 / DOI 10.1186/1471-2180-13-304 (prefetched manuscript and lit/PMC3879163_fulltext.xml): strains LCT-EF258 (post-flight mutant of CGMCC 1.2136) and LCT-EF90 (ground control), LB 37°C, trypsin, iTRAQ (Applied Biosystems), SCX, nanoACQUITY, TripleTOF 5600, ProteinPilot 4.0.8085, three replicates, fold-change >1.2. No reporter-to-strain table. The cited iTRAQ method is Unwin et al., Nat Protoc 2010, a generic protocol.
- Europe PMC supplementary archive lit/PMC3879163_supplements: 1471-2180-13-304-S1.doc is genomic Tables S1–S4 (repeats, SNP, InDels) plus GO/COG/KEGG figures. No proteomics channel map. No Zenodo, Figshare, or GitHub layout is cited. Linked SRA accessions SRR922447 and SRR922448 are the RNA-seq libraries, not the iTRAQ design.
- Literature search for PXD000326 and for LCT-EF258 plus iTRAQ reporter numbers returned only this paper and unrelated iTRAQ methods papers. No external channel table.

## Files

- `sandbox/PXD000326/BLOCKED.md` — this note
- No SDRF was built (see reason above).
