# BLOCKED: IPX0001870000 (PXD016302) — duplicate file label and mismatch with the stated group size

No SDRF is provided. The file names contain a duplicated identifier and the replicate count contradicts the protocol.

## What the deposit contains

- 18 raw files with group tokens embedded in the names: `mPFC_{control,CUMS,CUMS+ketamine}_repeat_1..3` and `NAc_{control,CUMS,CUMS+ketamine}_repeat_1..3`.
- Two files are named `..._XY-R`: one with no group suffix at all, and one labelled `(NAc_CUMS+ketamine_repeat_3)`. The NAc ketamine arm therefore has repeat_1 (P) and repeat_3 (R), with no repeat_2, while an unlabelled `XY-R` exists.
- Protocol: "each experimental group included four mice" for the phosphoproteomics, but the names provide only three repeats per arm.

## Why no SDRF

The unlabelled `XY-R` cannot be assigned, the NAc ketamine arm is missing replicate 2 while carrying a duplicate R identifier, and the stated four mice per group do not match three files per arm. Building rows would require guessing which file is which replicate.

## Unblock

A corrected run list with unique file names per sample, the missing NAc ketamine replicate, and confirmation of the true group size/replicate count.
