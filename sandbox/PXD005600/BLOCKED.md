# PXD005600: blocked

Reason: replicates-unknown. No source that could be read says which runs come from independent biological samples.
Unblock: the submitter (or a curator with the full text of doi 10.1111/tpj.13536) states, per run, the biological sample (plant growth and chloroplast isolation) it came from, what "single_A" and "single_B" denote, and how the CP, HS and single A/B preparations relate.

## What is established
- 42 RAW files inside four ZIP archives (the deposit lists only the archives): single_A (9), single_B (9), double_CP (12), double_HS (12). Member names were read from the ZIP central directories.
- Genotype follows the member name and the PRIDE protocol: WT (Col-0), stn7 (SALK_073254), stn8 (SALK_060869); in the double sets "stn" is used where the protocol names the stn7 stn8 double mutant.
- double_CP and double_HS each hold 3 WT and 3 mutant names (1-3), each acquired twice (CID and MSA methods by name). double_HS and double_CP appear to match the Heparin-Sepharose and unenriched chloroplast inputs of the protocol; this reading of the abbreviations is not confirmed.
- single_A and single_B each hold WT, stn7 and stn8 (1-3); the B files carry the suffix _02.
- Deposited MaxQuant evidence tables name the runs QAN031116_*, QAN080216_* and short names (double_CP: wt1_CID, stn1_MSA and so on).
- Raw headers of the 18 single_A and single_B files name the instrument "Orbitrap Velos Pro MS"; the PRIDE record says LTQ Orbitrap Velos.

## What is missing
- The numbers 1-3 are name suffixes only. The PRIDE record states no replicate design, and the raw header strings of the single_A/B files hold no sample description.
- The meaning of A and B (biological, technical or preparative) is stated nowhere that was read.

## Sources not read
- Publication (PMID 28295753, doi 10.1111/tpj.13536): not in Europe PMC; the publisher returned HTTP 403; Europe PMC supplementaryFiles returned 404. Its supplement was not read.
- A. Schoenberg's dissertation (https://opendata.uni-halle.de/handle/1981185920/14006): the repository served a bot check, which was not bypassed. It may describe the design.
