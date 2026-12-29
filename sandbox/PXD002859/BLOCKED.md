# PXD002859 (HDMSE part): not promoted

Reason: failed-review. The SILAC part of this accession is in `datasets/PXD002859/PXD002859-silac.sdrf.tsv`. The file here covers the 30 label-free HDMSE runs. It validates, but the independent review failed twice, so it was not repaired further.

Open finding: `comment[scan window lower limit]` and `comment[scan window upper limit]` say `not applicable`. The template means the overall m/z range of the method, and the Waters headers of all 30 runs give 50 to 2000.
Minor: `comment[ms2 scan range]` is missing (50 to 2000 m/z).

Unblock: set these values, record the change and pass a new independent review.

Also open for a person: the paper speaks of a triplicate harvest, but six vials per condition were measured. The draft keeps them as six replicates.
