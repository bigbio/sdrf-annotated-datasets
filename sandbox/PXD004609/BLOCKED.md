# PXD004609: not ready for datasets/

The text below is the annotating agent's report.

# PXD004609 - BLOCKED (no SDRF built)

Sea buckthorn (Hippophae rhamnoides cv. 'Chuisk') leaf, 4 C stress, 2D-DIGE + MALDI-TOF/TOF (He et al. 2016, PMID 27761102, PMC5054542).

## Why blocked
- The deposit has one data archive, LT.zip (plus LT.rar). LT.zip holds Bruker MALDI data for 39 excised gel spots (folders named by spot number), not one run per sample.
- Quantification was done on the DIGE images. The paper says spots were excised from colloidal-Coomassie-stained gels, but not which gel(s) or which samples each spot came from. The DIGE gels carry mixtures of Cy-labelled samples (control, 7 d, 14 d) and a Cy2 internal standard.
- So no file or spot can be assigned to a sample or condition.

## Sources read
PRIDE record and file list; paper full text; Europe PMC supplement (Additional file 1, gel images; Additional file 2, spot identification tables, read only by string extraction because no .xls reader is installed, so a gel assignment there is not fully excluded); LT.zip directory and one spot report; the first bytes of LT.rar.

## Other observations
PRIDE lists instrument "ultraflex"; the paper says ultrafleXtreme. The paper gives two different Mascot tolerance settings.

## What would unblock
The authors' statement of which gel(s), and so which sample mixture, each picked spot came from.
