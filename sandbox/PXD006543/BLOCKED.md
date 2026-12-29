# PXD006543: incomplete, held in sandbox

## Reason
All 498 raw files have a row, but 246 of them (121 DDA and 125 DIA E. coli limited-proteolysis runs)
have compound and concentration `not available`. Their search outputs pool a whole metabolite screen
(ATP, NAD, NADP, ADP, GTP, GMP, cAMP, L-methionine, 6-phosphogluconate, ribose 5-phosphate), so
vehicle, low and high concentration cannot be told apart.

## What would unblock it
A run list giving condition and concentration per IP number, from the authors or the STAR Methods of
the article (PMID 29307493; the full text was refused and not circumvented). The Methods would also
settle the limited-proteolysis protease, which is not listed in the SDRFs.

## State
Partial SDRFs; they have not been independently reviewed.

## Unconfirmed sample identities
Some deposited file names disagree with the names in the raw headers: IP812-819 (header IP312-319),
DIA IP820-823 (IP320-323), IP875/876 (IP875b1/b2), DIA IP898-901 (IP902-905) and DIA IP637
(IP636_DIA2). The SDRFs take `source name` from the deposited name. It is not known which name is
right, so for these rows the sample identity, the DDA-DIA sharing of a source name and the technical
replicate number must not be relied on. More generally, DDA and DIA runs share a source name on the
IP number in the file name only. The authors' run list would settle both.
