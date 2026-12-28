# PXD035502 BLOCKED

Reason: no channel-to-sample map. Two TMT 10-plexes (TMT1, TMT2; 13 fractions each) with no public record of which patient or compartment (CD8high / CD8low) is in which channel.

Unblock: the submitter provides a table of plex, channel, patient, compartment (and any empty, pooled or reference channel); or a curator obtains the article supplement (PMID 39739311, DOI 10.1093/bjd/ljae433) and it contains that table.

## Checked
- PRIDE record and file list: 26 mzML (TMT1/TMT2, fractions) and one .msf; no sample sheet or design file. The record says "ten samples" and combination by cell number, with no channel assignment.
- The deposited .msf, read by HTTP range requests (study definition, input files, workflow): 20 samples named only "<file set> - [channel]", no factors, study variables only Quan Channel and Sample Type. It covers both plexes and gives the fraction order.
- Europe PMC: abstract only; supplementaryFiles request returned a 230-byte response with no supplement. No matching preprint found by search.
- Publisher article page: refused (HTTP 403); not retried by other means.
- figshare search on the article DOI: no results.
- sdrf-tools channel-evidence (paper abstract and record): no map.
