# IPX0010243000 (PXD058159)

BLOCKED: the proteomics design behind these runs is not documented, and the filename condition
tokens cannot be resolved from any public source. No SDRF is provided.

- iProX: IPX0010243000 — https://www.iprox.cn/page/project.html?id=IPX0010243000
- ProteomeXchange: PXD058159 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD058159
- Organism: Mus musculus. Instrument (PX): timsTOF Pro. Publication: pending (none).

## What the record says

PX description: "CO-culture of Microglia and Neurons. The NC/APOE knocked down/CD74 knocked down
BV2 was stimulated by the ACP cystic fluid for 48 hours."

Deposited files: 30 Bruker run directories `YAS202210160026_1_<group>_<n>_Slot...d.rar`, one
`allPeptides.txt`, one SwissProt mouse FASTA. The 30 runs form 10 groups x 3 replicates:

- BV2_NC, BV2_APOE, BV2_CD74, BV2_CF, BV2_LDL
- APOE_CF, CD74_CF
- HT22_NC, HT22_CF, HT22_LDL

(BV2 is a mouse microglia line; HT22 is a mouse hippocampal neuron line. "ACP cystic fluid" is
adamantinomatous craniopharyngioma cyst fluid.)

## Why blocked

1. **No publication describes this proteomics experiment.** The obvious related paper
   (PMID 35525962, PMC9080190, doi:10.1186/s12974-022-02470-6, same ACP-cyst-fluid/microglia
   theme) describes single-cell RNA-seq and a BV2 + cyst-fluid experiment for 24 h, but it has no
   proteomics, no timsTOF, no HT22, no LDL, no knockdown and no co-culture. No other paper matching
   the design was found in Europe PMC.
2. **The group semantics are not recoverable.** The title says co-culture of microglia and
   neurons, but the runs are grouped separately as BV2_* and HT22_*; it is not stated whether
   CF/LDL groups are mono- or co-cultures, whether BV2_NC / BV2_APOE / BV2_CD74 are the
   cyst-fluid-treated groups (the description says so) or untreated controls, or what
   BV2_CF / APOE_CF / CD74_CF add to those. Deriving this from token order would be a guess.
3. **The acquisition mode and search parameters are unknown.** The run names carry no DDA/DIA
   token; the deposited `allPeptides.txt` (a MaxQuant output) is not readable because
   `download.iprox.org` (HTTP/HTTPS/FTP) is unreachable from this environment, and the `.d.rar`
   archives cannot be inspected. The required `comment[proteomics data acquisition method]`
   (DDA vs DIA) cannot be asserted.
4. **No sample sheet / design table exists** in the record.

## Unblock

An author-provided sample sheet (cell line, mono- vs co-culture, knockdown, stimulus (cyst fluid /
LDL / none), replicate), the acquisition mode (DDA or DIA) and search settings, or readable
`.d` / `allPeptides.txt` files. Do not infer the group map from filename token order.
