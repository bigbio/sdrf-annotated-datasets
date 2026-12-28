# PXD013823: blocked

Reason: spec-limitation. The independent review failed: 7 of the 16 rows are MS-only native-MS runs without fragmentation, but the SDRF labels them "Data-independent acquisition" because PRIDE has no MS1 term and the validator rejects reserved values. The review also found that comment[technical replicate] numbers different voltage stages.

Unblock: a PRIDE term for MS1-only acquisition (or a maintainer ruling), removal of the technical replicate column, and a new review.

The 16 raw files, ontology terms and Mascot modifications were found to agree with the sources.

Sources:
- https://www.ebi.ac.uk/pride/archive/projects/PXD013823
- https://europepmc.org/article/PMC/PMC6683010
