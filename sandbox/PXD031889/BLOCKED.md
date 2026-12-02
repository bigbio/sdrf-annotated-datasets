# PXD031889 — spectrum files and iTRAQ design unavailable

The [PRIDE file list](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD031889/files?page=0&pageSize=100) contains twenty `P150639_1..20.wiff.scan` sidecar files and one search result `.dat`, but no matching `.wiff` spectrum files. The [publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC9326478/) describes two sugar beet cultivars (SD and BS) at 59 and 82 days after emergence, analyzed using iTRAQ. It does not map cultivars, growth stages, or biological replicates to reporter channels or numbered deposited files.

A source-backed SDRF requires the missing `.wiff` acquisitions and a file/channel-to-sample design key. The `.wiff.scan` sidecars alone do not identify spectrum acquisitions for the required `comment[data file]` mapping.
