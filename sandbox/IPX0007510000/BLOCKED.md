# BLOCKED: IPX0007510000 — no run-to-sample mapping and wrong species field

No SDRF is provided. Ten TMT6 runs are delivered as serial archives with no sample sheet.

## What the deposit contains

- 10 archives `1.rar` … `10.rar` on a Q Exactive Plus.
- Protocol: isogenic *S. aureus* strains (vancomycin-sensitive vs intermediate-resistant), trypsin digestion, TMT-6plex labelling, Mascot search (10 ppm / 0.02 Da).
- The iProX species field says *Candida albicans*, which contradicts the *S. aureus* samples.
- No channel-to-sample table and no file-to-strain mapping.

## Why no SDRF

The TMT channels are unassigned, the serial archives cannot be mapped to strains/replicates, and the species metadata is wrong.

## Unblock

The channel-to-sample table per run, the file-to-sample mapping, and the correct organism.
