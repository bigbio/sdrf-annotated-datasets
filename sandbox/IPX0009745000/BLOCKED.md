# PXD056131 / IPX0009745000 - BLOCKED

**Project:** Effects of light and current on flavin and iron-reducing proteins during inorganic-carbon reduction to acetic acid by electroactive bacteria (Ochrobactrum/Bosea/Brucella) in a high-salt environment.
**Subproject IPX0009745001:** mixed electroactive-bacteria culture, Q Exactive, label-free.

## What the deposit contains
- Five generic RAW runs `2024-06-20_label_free_001.raw` ... `_005.raw`.
- Three Proteome Discoverer results (`bosea.pdResult`, `halo.pdResult`, `shin2.pdResult`), i.e. the same five runs searched against three different organism databases.
- Protocols: "target group and control group" were set up to test current and light effects; no sample sheet, group table or run-to-condition map.

## Why no SDRF is proposed
The study clearly has at least a target and a control condition (and possibly light/current combinations), but the deposit never says which of the five numbered runs is the control, which is light-exposed, which is current-treated, or whether any runs are replicates. The pdResult files are database-search outputs named by organism, not by condition.

An SDRF needs one row per run with a sample identity and a defensible group variable. With five unlabelled `label_free_00N` runs and no condition mapping, assigning any run to target/control/light/current would fabricate the design.

## What would unblock it
A run-to-sample sheet naming, for runs 001-005, the light/current condition and the biological replicate (or stating that all five are replicates of one condition), plus which organism(s) each sample contains.
