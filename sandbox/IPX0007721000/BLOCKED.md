# PXD047780 / IPX0007721000 - BLOCKED

**Project:** CircFKBP8(5S,6)-encoded protein (MATCRP) — identification of MATCRP and its binding proteins by IP/co-IP.
**Subprojects:** IPX0007721001 (oe-MATCR HEK293, anti-Flag) and IPX0007721002 (cynomolgus macaque DLPFC, anti-MATCRP).

## What the deposit contains
- HEK293: `HEK293-1.raw` and `HEK293_GEL.raw` (plus search archives).
- Monkey: `Monkey-1.raw`, `Monkey-2.raw`, `Monkey-3.raw` and `Monkey_GEL.raw` (plus search archives).
- Protocols: anti-Flag / anti-MATCRP immunoprecipitation, SDS-PAGE, in-gel trypsin digestion, Q Exactive, Mascot/Proteome Discoverer identification.

## Why no SDRF is proposed
These are gel-band identification experiments, not a quantitative design. The deposit does not say what the numbered runs (`HEK293-1`, `Monkey-1/2/3`) are relative to the `_GEL` run - whether they are replicate lanes, in-solution vs in-gel digests, or different animals/transfections - and there are no group definitions.

An SDRF needs a sample identity and at least a defensible sample-level factor. With two HEK runs and four monkey runs of undefined relationship, any grouping (e.g. treating Monkey-1/2/3 as replicates and GEL as a fraction) would be invented.

## What would unblock it
A sample sheet explaining the numbered vs `_GEL` runs (replicate/lane/fraction/animal), and confirmation of which runs belong to the MATCRP band versus a control.
