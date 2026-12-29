# PXD011174: BLOCKED

Reason: no source assigns iTRAQ reporter channels (or the four file sets) to samples.

Unblock: the submitter provides, for each of the four file sets (#1, #2, 6i, 7i), the sample (group, animal code, storage day) on every iTRAQ reporter.

## Details
- no-channel-map: No source assigns iTRAQ reporter channels to samples. The PRIDE sample processing protocol lists sample codes per group and storage day, but no reporter. The paper names the 8-plex kit only; its two supplementary figures, the mzML headers and the Mascot XML exports examined give no sample-to-reporter assignment.
- no-sample-map: The deposit holds 48 mzML files in four sets (QPB_1604 iTRAQ #1, QPB_1604 iTRAQ #2, GDA sheep 6iTRAQ, GDA_ram_001 7i) of 12 fractions each. No source says which set holds which of the two described experiments (lycopene LP200 or vitamin E VE200) or which samples.
- contradicting-evidence: The paper describes an Orbitrap Fusion with an Easy-nLC 1000; the PRIDE record says TripleTOF 5600 and the mzML headers give AB SCIEX WIFF sources. The paper also covers only the lycopene experiment. Set GDA_ram_001 7i was searched against a different database build (GDP1957, 2017) from the other three (GDP1005, 2016), and its relation to the described design is not stated. Control code 5-8 appears in both experiments.

Organism Ovis aries (Hu lambs), longissimus thoracis muscle. Paper: PMID 33573002.
No SDRF was built, because every row would need an invented sample-channel assignment.
