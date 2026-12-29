# PXD014694: BLOCKED (sandbox)

Reason: the second independent review failed both drafts. The variable modifications searched, recorded in the deposited ProteinPilot .group files, are not listed in comment[modification parameters] (only fixed Carbamidomethyl is), and the search tolerances are not annotated.

Unblock: a curator reads the Paragon search settings in the .group files, adds the searched variable modifications and the tolerances with their evidence, rebuilds both SDRFs, and has them reviewed.

## Details (from review/report2.json and review/report2-dda.json)
- The reviewer read RESULTD2_1.group and D2andD7Library.group (XML stored with the two nibbles of each byte swapped): ID focus "Biological modifications", search effort "Thorough", special factor "Gel-based ID".
- Variable features named by the reviewer include Oxidation (M), Gln->pyro-Glu, Deamidated (N, Q), Glu->pyro-Glu, protein N-term Acetyl and Propionamide (C). The Paragon set is larger, so the selection rule needs to be stated.
- Instrument preset in the same files: MS 0.05 Da, MS/MS 0.1 Da.
- The evidence manifests' limitation saying no source read enumerates the variable modifications is superseded by this finding. The annotator did not parse the .group content.
- Minor: no .wiff.scan files are deposited; the saved header dump lacks the acquisition paths of RAWD2_3.wiff and RAWD7_3.wiff (the reviewer re-read them: 3.wiff and 6.wiff).

The SDRF drafts, provenance records and review FAIL entries are unchanged. Sample, replicate, file and instrument assignments were found supported.
