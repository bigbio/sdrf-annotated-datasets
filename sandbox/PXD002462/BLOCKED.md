Reason: no-sample-map. No source read states which PTP bait (or replicate, or control) any of the 88 deposited raw files holds; the files are named only by numbers.
Unblock: the submitter provides a table linking each raw file number to bait PTP and biological replicate (or a curator obtains it from the paper's supplementary tables, if they carry run numbers).

Checked:
- PRIDE project record and file list: 88 RAW, 88 RESULT, 88 PEAK, 88 mzTab; no design or sample table seen in the list.
- One mzTab (28295): title is the run number, sample description "Example Sample Set"; no bait.
- Start of one PRIDE XML (28295): title 28295, label "PTP", sample "Example Sample Set"; no bait.
- Paper (PMID 27432908, PMC5013315 web page): 68 baits plus 18 replicates (86 experiments) against 88 raw files; the text read gives no run-to-bait mapping. The separately analysed control runs are not the deposit's mapping.
- Supplementary files not read: Europe PMC says the article is not open access; the publisher link returned HTTP 403; the PMC file links returned a "Preparing to download" page instead of the file. None of these was worked around.
- Some first requests to ftp.pride.ebi.ac.uk were reset in transit; later requests succeeded.
