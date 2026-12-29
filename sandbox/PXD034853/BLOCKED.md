# PXD034853 BLOCKED: gel-to-sample mapping of the excised spots is not established

## Reason
The draft SDRF assigns all 38 spot files to one pooled source, "rabbit-seminal-plasma-2D-DIGE-mixture".
That assumes every spot was cut from gels carrying the same mixture of samples. No public source read so far says so:

- The PRIDE protocol says differentially labelled samples were mixed and run on 2D gels, and spots of interest excised,
  but not which gel each spot was cut from. Spots may come from separate single-condition preparative gels.
- The number of males, pools and gels is unknown.
- The paper (PMID 35964478, doi:10.1016/j.theriogenology.2022.07.018) compares fresh and cryopreserved semen; only its abstract was read.

Grouping by the shared source name would merge preparations that may differ.

## What would unblock it
The gel of origin of each spot, and the samples loaded on each gel, from the submitters or the full paper.

## State of the files
The SDRF, evidence and provenance are an identification-only draft. It passes validation, and an agent review recorded PASS
with the unknown gel of origin listed as a limitation. That judgement on the shared source is superseded by this block.
