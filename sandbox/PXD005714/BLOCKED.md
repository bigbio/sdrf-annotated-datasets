# PXD005714: BLOCKED

Reason: no-channel-map for 5 of 101 raw files (F_160510_1296_acetylome_triplicate_HpH_Fr20-Fr24.raw). No source states which samples or TMT channels they hold.

Unblock: the submitter confirms they are reinjections of the set 1296 acetylome fractions 20-24 with the same channel assignment (or states what they hold), or a maintainer accepts leaving them out.

Details
- They are not in the deposited combined search (which covers the other 96 runs and labels every channel). Only their names, and a 135 min method versus 75 min for the 160309 runs, suggest reinjection. Their raw headers give no sample description.
- The drafts PXD005714-proteome.sdrf.tsv and PXD005714-acetylome.sdrf.tsv cover the 96 runs with a stated map and pass validation.
- If confirmed: add the 5 files to the set 1296 acetylome rows as technical replicate 2 (and technical replicate 1 for the 160309 rows), rebuild and re-validate.
