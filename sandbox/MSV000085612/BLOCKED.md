# BLOCKED: MSV000085612


Proteome and phosphoproteome of liver from diet-induced obese (DIO) and lean mice after dietary fat (MassIVE; no associated publication).

## Why no SDRF
- 45 raw files. The 28 global-proteome files are named only by animal number and fraction (e.g. 3, 6, 10, 11, 14, 17, 19, 28, 34, 37, 38, 40, 41, 44; _Global_Sol / _Global_Insol). Nothing read says which numbers are DIO and which are lean.
- The 17 phosphoproteome files carry DIO/Lean labels, but with irregular repeat naming (DI03, DI0-3, repeat, repeat2); they cannot be linked to the global animals.
- Group assignment from file numbering would be a guess.

## Tried
- Range-reads of raw headers: MassIVE returned HTTP 429 every time.

## What would unblock
The animal number to diet group table (and fraction/replicate meaning) from the submitter, or a publication.
