# PXD016625: blocked, no TMT channel-to-sample map

Dataset: rat liver, Rhizoma Paridis-induced hepatotoxicity
(https://www.ebi.ac.uk/pride/archive/projects/PXD016625, https://doi.org/10.1038/s41598-020-63632-1).
No SDRF was written.

## What the public record shows

- The deposit holds one `HY-D-Rat.mzML` (converted by Proteome Discoverer 1.4) and `HY-D-Rat.pep.rar`; no Thermo raw files.
- The pepXML header lists ten input raw files (`HY-D1.raw` to `HY-D10.raw`), so the single mzML appears to hold ten fractions.
- The pepXML search used a "TMT 10plex (Custom)" quantification method and TMT6plex static modifications. The paper and
  the PRIDE record call the labelling iTRAQ (with a "TMT Reagent-Multiplex Buffer Kit"), and PRIDE lists an iTRAQ8plex modification.
- The paper says one replicate was made of three high-dose (H) animals and compares H with control (figure label "H_vs_O").
  It also describes low and medium dose groups.

## What was tried

PRIDE record and file list, the article full text, its supplementary file (metabolomics methods and primer table only),
the proteomics figure captions, the deposited pepXML and the first part of the mzML. None states which reporter channel
carries which sample, how many channels were used, or how many animals or pools each channel holds.

## What would unblock it

From the authors: the channel to sample (or pool) table for the TMT experiment, confirmation of the reagent (TMT or
iTRAQ), and preferably the ten fraction raw files.
