# PXD021584 - BLOCKED (compartment of the D15 runs unknown)

Label-free 2D-LC (SCX fractions) HDMSE (Waters Synapt) study of pooled plasma from children with B-cell acute lymphoblastic leukemia, comparing peripheral blood and bone marrow plasma at diagnosis (D0) and end of induction (D28). The only raw deposit is LLA.zip (236 GB). Its central directory, read by range request, lists 150 Waters .raw folders: 5 groups x 3 replicate injections (R001-R003) x 10 fractions (F001-F010). The groups are DO_SG, DO_MED, D15, D28_SG and D28_MEDULA.

Reason: the 30 D15 runs cannot be given an organism part. Their names and raw headers ("Load Sample D15 CAROL") state no compartment, while the other four groups do. The publication describes only D0 and D28 and pooled plasma "for each B-ALL group". Neither the PRIDE record, the two supplementary tables nor the authors' related open-access paper (PMC9040137) describes a D15 sample. The curation rules do not allow "not available" for organism part, and leaving 30 deposited runs out, or guessing blood or marrow, is not supported.

Unblock: the submitter states the D15 material (peripheral blood or bone marrow plasma, or other) and the pooled patients. A curator could instead decide to annotate only the 120 D0/D28 runs, which are otherwise resolvable.

What was checked: PRIDE record, file list, README and checksum; Europe PMC full text and supplementaryFiles (Table_1.xls and Table_2.xls, searched as text strings, no D15 hit); LLA.zip listing and 149 of the 150 _HEADER.TXT files read from it; related papers PMC9040137 and PMC9523196. The NCBI PMC article page returned a bot check and was not pursued.

Notes for a later annotation: R001-R003 are repeat injections of a pool (technical, not biological, replicates). The paper states nine salt fractions; the deposit has ten per injection (the first is the sample load). Instrument Synapt HDMS, trypsin, iodoacetamide, label free.

Public URL: https://www.ebi.ac.uk/pride/archive/projects/PXD021584
