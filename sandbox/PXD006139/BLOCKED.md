# PXD006139: BLOCKED

## Reason
`sdrf-tools rules` blocks the two label-free files (`PXD006139-lfq-human`, `PXD006139-lfq-mouse`): it expects TMT because the PRIDE record registers TMT for the whole project.
The sources show these runs are the non-TMT experiments: the paper runs them on an Orbitrap Elite (TMT runs on a Fusion Lumos), and the deposited search has multiplicity 1 and no reporter intensities.
The independent reviewer judged the blocker a false positive, but it still fails those two files. TMT labels must not be added to them.

The three TMT files passed independent review with minor findings only. The dataset is kept together here because it is incomplete without the label-free runs.

## What would unblock
A maintainer-accepted exception for the label rule, or a rule that handles projects mixing labelled and label-free runs.

## Contents
Five SDRFs covering all 31 raw files once, each with `.evidence.json`, `.provenance.json` and `.report.md`.
