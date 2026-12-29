# PXD006754: not ready for datasets/

Failed review twice.

## Latest review of PXD006754 (FAIL)
Sample identity (18 mice), channel and file mapping are supported. Input rows assert an acetyl search modification that the input search did not use, input runs are encoded as fractions of the acetyl runs, and Lys-C is missing from the digestion.

- **important** (comment[modification parameters] 'NT=Acetyl;AC=UNIMOD:1;TA=K;MT=Variable', the 18 input rows (ID27245_01, ID27246_01, ID27247_01)): The search of the input runs had no acetyl modification. Correction: do not assert Acetyl (K) for the input runs (for example, give the input runs their own SDRF without that column), and correct claims c19-c23, which say the acetyl and input workflows are identical (they also differ in maximum missed cleavages, 4 vs 2).
- **important** (comment[fraction identifier]=2 on the 18 input rows): The unenriched input run is encoded as fraction 2 of the same sample and technical replicate 1 as acetyl-IP run _01, so a pipeline combines enriched and unenriched runs as fractions of one measurement. The manifest limitation does not prevent this. Correction: represent input and acetyl-IP runs so that they are never merged (for example, two SDRF files, each with fraction identifier 1).
- **important** (comment[cleavage agent details], all rows): Digestion was sequential Lys-C then trypsin; only Trypsin is recorded. Correction: add a second comment[cleavage agent details] column with NT=Lys-C;AC=MS:1001309.

