# PXD053520 - BLOCKED

## Reason
The sample identity and design of the 24 raw files cannot be established from public evidence. No SDRF was built.

- The only sample information is in the run names: `<aa|mp|pp>_<Cas9|PKH>_<1-4>`. No source gives the meaning of `aa`, `mp`, `pp`, `Cas9` or `PKH`. The PRIDE record does not define them and its sample attributes carry no condition. Reading them as parasite life stages or as a control line versus a knockout would be a guess.
- The suffixes 1-4 are run-name suffixes. They do not establish biological replicates, and no source says whether they are biological replicates or technical injections.
- The protocol (SDS-PAGE, in-gel digestion, "proteins were eluted with NuPAGE sample buffer") suggests an enrichment or pull-down, not a whole proteome. Whether it was an enrichment, and the bait and input design, are not stated, so characteristics, organism part and factor values cannot be written.
- The organism is inconsistent. PRIDE lists Trypanosoma brucei (NEWT:5691). The MaxQuant parameters (`parameters.txt`) and the protein groups point to *Leishmania mexicana* (TriTrypDB-64 L. mexicana MHOMGT2001U1103 FASTA, `organism=Leishmania_mexicana_MHOM/GT/2001/U1103`), and the publication is about L. mexicana. The strain would have to be confirmed against the paper.

## Publication search
PRIDE links no publication. A Europe PMC title and keyword search found PMID 40997810, "A Leishmania virulence factor harnesses an allosteric kinase switch to regulate its ubiquitin ligase activity" (Mol Cell 2025, doi 10.1016/j.molcel.2025.09.002). The title matches the PRIDE title, the PRIDE abstract is the same text, and the senior authors match the PRIDE submitter and lab PI (Butter, Janzen, Lorenz). A search for "PXD053520" returns no Europe PMC hit, so the link rests on title and authors, not on an accession citation.

The full text and supplement could not be read:
- Europe PMC: not in PMC (`inEPMC` N, `hasSuppl` N), and the `supplementaryFiles` endpoint returned 404.
- The publisher page (doi.org redirects to cell.com) returned 403 behind a bot challenge. I did not work around it.
- The repository copies listed by Unpaywall were not readable. The MPG hdl link returned 403, the DORA page had no file link, and openagrar reset the connection.
- No bioRxiv preprint of this study was found. The related preprint PPR1211082 is a separate study.
- A figshare search returned nothing relevant.

## Evidence checked
- Record and file list: `evidence/pride.json`, `evidence/files.json` (24 raw files plus `txt.zip`). The MaxQuant output `txt.zip` from PRIDE was downloaded to a separate directory and read.
- MaxQuant 2.4.2.0, all 24 runs: Trypsin/P specific, max 2 missed cleavages, fixed Carbamidomethyl (C), variable Oxidation (M) and Acetyl (Protein N-term), MS/MS tolerance 20 ppm (FTMS), match between runs on. Instrument: Q Exactive Plus (PRIDE; the file names carry `QEP2`).
- The `proteinGroups.txt` LFQ columns repeat the aa, mp and pp by Cas9 and PKH by 1-4 layout, and add no condition labels.

## What would unblock it
The paper or its supplement (STAR Methods, key resources table, figure legends) saying: what aa, mp, pp, Cas9 and PKH are, whether 1-4 are independent biological replicates, and the exact strain and enrichment design. Alternatively, an author-provided sample table. With that, annotate as label-free DDA, Q Exactive Plus, trypsin, the MaxQuant settings above, and 24 rows (3 x 2 x 4), with a factor value per the paper's design.
