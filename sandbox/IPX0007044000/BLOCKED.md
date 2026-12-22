# BLOCKED: IPX0007044000 (PXD045090) — digestion enzyme not stated

No SDRF is provided. The I/R + sacubitril/valsartan design is clear, but the required digestion enzyme is absent.

## What the deposit contains

- 27 raw runs named `KB_1..`, `MoXing_1..`, `GeiYao_1..` (pinyin tokens: KB = blank/control, MoXing = model, GeiYao = drug-treated), consistent with the described mouse I/R model and 60 mg/kg sacubitril/valsartan treatment.
- Data processing: MaxQuant 1.6.10.43 + maxDIA v2.0.3.1 with default settings, DIA; PX XML Q Exactive HF.
- The sample-processing protocol describes only anaesthesia, intubation and LAD ligation — no protein extraction, digestion, reduction or alkylation step. No publication is linked.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; "default maxDIA settings" does not state the protease. The group tokens are readable but the enzyme is not, so the SDRF cannot validate honestly.

## Unblock

The digestion protocol (enzyme, missed cleavages, reduction/alkylation), plus confirmation of the KB/MoXing/GeiYao group mapping and replicate count.
