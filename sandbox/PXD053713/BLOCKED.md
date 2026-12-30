# PXD053713: HeLa and fetuin SDRFs held

The glycoprotein and serum SDRFs of this accession are not covered by this note.

## PXD053713-HeLa.sdrf.tsv (6 runs)

**Reason:** The second independent review failed. comment[collision energy] (30% NCE; raw files: stepped 25, 30, 40), comment[ms1 scan range] (300-1500; raw files: 400-1500) and comment[ms max charge] (6; 7 in the 240401, 240907 _2 and 240916 runs) follow the paper's generic method and contradict the method summaries in the raw files.

**Unblock:** A curator sets the three columns per run from the raw files, records the disagreement with the paper, and has the file reviewed again.

## PXD053713-fetuin.sdrf.tsv (2 runs)

**Reason:** No source states the tissue or fluid of the purified bovine fetuin-A, so characteristics[organism part] is `not available`, which the corpus curation rule rejects. These rows also still carry the paper's generic collision energy, MS1 scan range and maximum charge, which were not checked against their raw files.

**Unblock:** A curator accepts a value for organism part, or a supplier certificate or the submitters state the source material of Promega V4961; then check the three acquisition columns against the two raw files and review the file.

## Checked
- PRIDE record: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD053713
- Deposited raw files: https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/10/PXD053713/
- Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC12057997/
- Supplier product page and safety data sheet (no source material stated): https://www.promega.com/products/mass-spectrometry/glycosidases/fetuin/ and https://cloud.promega.media/wdn/asset/fab52799-240c-4738-865d-070646b61122/V4961-en-US.pdf
- UniProt P12763: https://rest.uniprot.org/uniprotkb/P12763.json
