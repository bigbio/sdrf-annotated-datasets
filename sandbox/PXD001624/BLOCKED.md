# PXD001624 - BLOCKED (ICPL channel-to-condition map not accessible)

PXD001624 is the cytoplasmic proteome of Pseudovibrio sp. FO-BEG1 under phosphate limitation and surplus, labelled with 4-plex ICPL (light, medium, heavy, super-heavy), separated on SDS-PAGE into five slices and digested with trypsin and Glu-C. The deposit holds 10 RAW files (Run_1-1 to Run_1-5 and Run_2-1 to Run_2-5); the deposited result files title these as replicate 1 and replicate 2, slices 1 to 5.

Reason: no source that could be read assigns the four ICPL labels to samples. The paper names three cytoplasmic conditions (-Pi T1 as reference, +Pi T1, -Pi T2) but not their labels, nor what the fourth channel holds. It refers to Table S1 of the supplemental material for the ICPL scheme. The data-processing text also mentions "reference runs" besides the biological samples without identifying them. The deposited mzTab headers give only replicate and slice.

Unblock: Table S1 of doi:10.1128/AEM.04167-14, or a statement from the submitter giving the sample in each of the four ICPL channels for Run_1 and Run_2.

Checked: PRIDE project record and file list; the paper's full text on the NCBI PMC article page; mzTab headers of Run_1-1 and Run_2-1; the head of the Run_1-1 PRIDE XML; a web search; a figshare search by DOI (no result). Not readable, and not retried by other means: Europe PMC fullTextXML (HTTP 500) and supplementaryFiles (article not open access), the PMC supplement files (bot check), the ASM supplement file (HTTP 403, bot check), and a 2012 dissertation listed by a web search on pure.mpg.de (HTTP 403).

Further point for any later annotation: the PRIDE instrument field (LTQ Orbitrap Velos) and the file names (velos) disagree with the protocol text and result files (LTQ); this needs the raw-file headers.

https://www.ebi.ac.uk/pride/archive/projects/PXD001624
