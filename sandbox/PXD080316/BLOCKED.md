# PXD080316: in sandbox (second independent review FAIL)

## Reason
The SDRF was repaired once after the first independent review. The second review still fails it on one important finding:

- `comment[instrument]` says LCMS-8060NX on all four rows. The raw headers of all four `.lcd` files select LCMS-8060, and the Skyline document says LCMS-8060. Only the PRIDE record, the protocol and a source folder name say 8060NX.

## What would unblock it
- Set `comment[instrument]` to `NT=LCMS-8060;AC=MS:1002999` on all rows, record the conflict as resolved by the raw headers (keeping the 8060NX statements as a limitation), update the matching uncertainty entry, and run a new independent review.

## Other open points (not blocking)
- Injection volume (10 uL GSSSG, 2 uL control) is confounded with treatment; peak areas are not comparable between conditions.
- Disease and tissue of origin of the primary T cells are not established.
- "immunoprecipitation" is not a PRIDE/EFO enrichment term; `sdrf-tools structure` rejects "not applicable" in the cell line columns of the primary T cell rows.
- The deposited CysS-SSG formula has one hydrogen more than expected; worth raising with the submitters.

Validation (`parse_sdrf validate-sdrf --use_ols_cache_only`) passes with warnings. See the two review reports.
