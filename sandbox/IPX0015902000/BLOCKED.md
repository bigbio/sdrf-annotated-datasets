# BLOCKED: IPX0015902000 — digestion enzyme not named

No SDRF is provided. The DNA pull-down design is clear, but the protease is deliberately left generic.

## What the deposit contains

- 4 raw files `YAS202407010024-1-MILD-NEG`, `MILD-POS`, `STRONG-NEG`, `STRONG-POS` on a Q Exactive.
- Protocol: biotinylated VE-Cadherin promoter pull-down from tumour cells under mild and strong lysis, streptavidin capture, gel separation; 'the test sample was treated with an appropriate amount of enzyme (mass ratio 1:50) and enzymatically hydrolyzed at 37 °C for 20 hours'.
- The enzyme is never named; MaxQuant 1.6.14 is mentioned without settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; 'an appropriate amount of enzyme' does not identify the protease.

## Unblock

The name of the digestion enzyme and the MaxQuant search parameters.
