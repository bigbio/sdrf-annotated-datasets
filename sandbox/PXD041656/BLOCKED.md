# PXD041656: blocked (no channel map)

Reason: no-channel-map. Each of the 32 runs is a triplex dimethyl mixture (control, SA, FB1; or pHMI, avrRxo1 D193T, avrRxo1), and no source that could be read says which treatment carries the light, medium or heavy label.

Unblock: Supporting Table S11 ("Labeling scheme for HUNTER") of Barghahn et al. 2023 (doi:10.1111/tpj.16356), or a light/medium/heavy to treatment table from the authors, stating it for every run (including any label swap between replicates or time points).

## What was checked

- PRIDE record: names the three reagents and the two triplex sets, but no assignment. The order in which the treatments are listed is not a statement of the labels.
- PRIDE files: both MaxQuant output archives (mqpar.xml, parameters.txt, summary.txt) define Labels0/1/2 and time and replicate per run, but no treatment names. The two FASTA archives hold sequences only.
- Publication (open repository copy at FreiDok plus, record 276596): Methods point to Table S11 for the labeling scheme. The article text and figures do not give it.
- Table S11: not obtained. The publisher refused the article download (HTTP 403), so no other publisher file was requested. bioRxiv (preprint 10.1101/2022.12.23.521742) answered HTTP 429. Europe PMC supplementaryFiles returned an error document for both the article and the preprint.
- The companion proteome deposit PXD041377 is label-free DIA and carries no channel information.

## What is established

See PXD041656.runs.tsv: treatment set, time point and biological replicate of all 32 runs. Only the channel column is open.
