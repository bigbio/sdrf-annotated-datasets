# PXD009555: sandbox draft, not for datasets/

Unknown: No text that was read says whether sample columns CON1-3 and ZDF1-3 are separate rats, or gives n. The supplement shows the columns with unpaired t-tests but has no such sentence, and the article main text could not be read.

State: characteristics[biological replicate]. PXD009555.sdrf.tsv: 84 of 84 rows set to "not available". Source names and all other cells are unchanged and nothing is collapsed; numbered source names do not assert biological independence.

Read: PubMed abstract, PRIDE records and all 7 supplements from figshare. Not read: the article main text (closed at ACS, not in PMC, no repository copy listed by OpenAlex).

Would resolve it: The article main text (methods or legends stating the number of rats per group and time point), or a statement or sample sheet from the authors.

Validation: parse_sdrf rejects "not available" in characteristics[biological replicate], so this file cannot sit in datasets/.

Any earlier PASS review in the provenance record covers the previous content, not this one.
