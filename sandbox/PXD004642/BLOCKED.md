# PXD004642 — BLOCKED: run-to-(mouse, time point) map not recoverable

**Dataset:** Regulation of highly homologous major urinary proteins in house mice quantified with label-free proteomic methods (Enk et al., Mol BioSyst 2016;12:3005, PMC5166567).
**Design per paper:** urine from 13 male wild-derived house mice (*Mus musculus musculus*), sampled under standard housing (t1) and again after transfer to semi-natural enclosures (t2), a within-subject design. Each of the 26 samples was measured once by IDA and once by SWATH on a TripleTOF 5600+.
**Deposit:** 52 centroided mzML files (no vendor .wiff):
- IDA: `MUP_01..13`, `MUP_19..31`
- SWATH: `MUP_{1..13,19..31}_SWATHa`

The compared variable is housing condition / time point, paired by individual.

**Why blocked:** nothing links the file numbers to a mouse or to t1/t2. The two blocks 1–13 and 19–31 *look* like t1 and t2 of the same 13 mice, but that is an unsupported guess. The mzML `sourceFile` path ('36 Samples DomSub_Herbst15_5600') shows the numbers come from a larger 36-sample series (Table 1: 36 individuals, 18 sampled twice), so number ≠ individual cannot be ruled out.

## Sources checked
1. PRIDE project record and file list (protocols defer to the manuscript).
2. Paper full text (Europe PMC PMC5166567): Methods (animal housing, urine sampling, SWATH) and Table 1.
3. ESI `MB-012-C6MB00278A-s001.pdf` (Europe PMC supplementaryFiles): Figs S1–S2 and text on t1/t2 protein concentrations, with no run list.
4. RSC article page: behind a Cloudflare challenge (not bypassed).
5. mzML headers (HTTP range reads of MUP_01, MUP_19, MUP_1_SWATHa, MUP_19_SWATHa): `sourceFile` names and folders only, no sample metadata.

## What would unblock it
The authors' run key (file number → mouse ID, t1/t2). Also note that only mzML is deposited, not the vendor raw files.
