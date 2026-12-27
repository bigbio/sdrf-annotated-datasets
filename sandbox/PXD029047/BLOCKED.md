# PXD029047: BLOCKED (sample-to-run map not establishable)

Paper: Schreiber et al., Mol Cell 2021, PMID 34798055, doi:10.1016/j.molcel.2021.10.024.
Organism: Saccharomyces cerevisiae (recombinant proteins in vitro, and proteins purified from yeast).
No SDRF, evidence manifest or provenance record was produced.

## Why

The deposit holds 22 acquisitions: 13 Thermo .raw, 3 SCIEX .wiff (with .wiff.scan) and 6 Bruker .d folders inside in_vivo_tims_RAW.zip. None can be tied to the experimental condition it measures.

1. In vivo (6 timsTOF runs, numbered 40 to 45). The paper compares endogenous Atg3 from cells with wild-type Atg1 and with Atg1 D211A. No source says which number is which genotype. The MaxQuant experiment names are only 40 to 45. SampleInfo.xml has only the same numbers and tray positions. Supplementary Figure S6F/G shows two replicates per genotype (4 samples) without run names, while 6 runs are deposited.
2. In vitro (16 runs). The paper describes many kinase reactions on different Atg proteins. No design table links a run to a substrate set, Atg1 form (wild type, D211A or none), time point or replicate. The MaxQuant output has no experiment names. File names carry only dates and serial numbers. Embedded sample names, where present, are generic.

Identified proteins differ between runs, but they show what was detected, not what was put into the reaction, and they do not separate Atg1 wild type from D211A controls. Assigning genotype from phosphosite intensities would use the study result to define the sample labels.

## Sources checked

PRIDE record and file list; article full text; supplements mmc1 (figures, strain and plasmid tables), mmc2 (Table S1, phosphosites per dataset, no per-run columns), mmc3 (Table S4, oligonucleotides) and mmc4 (article plus supplement, text extracted, not read in full); MaxQuant summary.txt, parameters.txt and evidence.txt in the three combined archives; the two Atg3 xlsx tables in the timsTOF archive; .wiff sample metadata; .raw header and trailer strings; Bruker SampleInfo.xml. Europe PMC supplementaryFiles returned HTTP 500, so the supplements came from the publisher's CDN.

## What would unblock it

A run sheet from the authors (B. C. Collins, PRIDE submitter) giving, for each file: substrate proteins, Atg1 form, reaction condition or time, enrichment (yes/no), replicate, and for runs 40 to 45 the yeast strain (yAS_476 wild type or yAS_538 D211A) and replicate. Also state whether any run is a test injection to be excluded.

## Run inventory (all 22; none annotated)

"Top proteins" are the four with the highest summed intensity in the deposited MaxQuant evidence.txt. They are not a sample assignment.

| run | instrument | experiment class | embedded sample name | top proteins | missing |
|---|---|---|---|---|---|
| collinsb_J140319_001.wiff | TripleTOF 5600 | in vitro kinase reaction | AS_1.2_T_ph | VPS15, VPS34, ATG8, BECN1 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_K140727_001.wiff | TripleTOF 5600 | in vitro kinase reaction | test_AP_Anne | ATG4, ATG1, ATG13, ATG3 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_K140727_002.wiff | TripleTOF 5600 | in vitro kinase reaction | test_AP_IMAC_Anne | ATG4, ATG1, ATG13, ATG12 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_060.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG12, ATG1, ATG13, ATG17 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_061.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG3, ATG1, ATG7, ATG13 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_062.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG16, ATG5, ATG4, ATG13 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_064.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | G3P3, ATG12, CON__Q9R4J5 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_065.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG1, ATG13, ATG3, ATG7 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_066.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG4, ATG16, ATG5, ATG13 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_068.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | CON__Q9R4J5, ATG4, ATG16, ATG3 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_069.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | CON__Q9R4J5, ATG16, ATG4, G3P3 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_071.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG1, ATG13, ATG10, ATG31 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_072.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | CON__Q9R4J5, ATG17, ATG16, ENO2 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_073.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | CON__Q9R4J5, ATG16, YD061, PFD6 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_075.raw | LTQ Orbitrap XL | in vitro kinase reaction | test_phos | ATG4, ATG1, ATG13, ATG3 | substrate set, Atg1 form, condition and replicate not stated |
| collinsb_O1407_076.raw | LTQ Orbitrap XL | in vitro kinase reaction | none found in file header | ATG4, ATG1, ATG13, ATG3 | substrate set, Atg1 form, condition and replicate not stated |
| A201210_bcc_atg3_Fe_40_747.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_40 | IF5A1, TSL1, TPS3, PFKA2 | genotype (Atg1 WT or D211A) and replicate not stated |
| A201210_bcc_atg3_Fe_41_748.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_41 | ARC1, SYEC, ACAC, SYMC | genotype (Atg1 WT or D211A) and replicate not stated |
| A201210_bcc_atg3_Fe_42_749.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_42 | RPAC2, ACAC, PFKA2, ARC1 | genotype (Atg1 WT or D211A) and replicate not stated |
| A201210_bcc_atg3_Fe_43_750.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_43 | PFKA2, SYEC, ARC1, RPAC2 | genotype (Atg1 WT or D211A) and replicate not stated |
| A201210_bcc_atg3_Fe_44_751.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_44 | ACAC, TSL1, PFKA2, IF5A1 | genotype (Atg1 WT or D211A) and replicate not stated |
| A201210_bcc_atg3_Fe_45_752.d | timsTOF Pro | endogenous Atg3 purification, phospho-enriched | A201210_bcc_atg3_Fe_45 | ACAC, RPAC2, PFKA2, ARC1 | genotype (Atg1 WT or D211A) and replicate not stated |

## Technical values already established (for a later annotation)

- Search (MaxQuant 1.6.12.0): Carbamidomethyl (C) fixed; Oxidation (M), Acetyl (Protein N-term), Phospho (STY) variable; up to 2 missed cleavages; summary.txt lists Trypsin/P.
- Digestion per Methods: Lys-C then trypsin for in vitro reactions; trypsin only for endogenous samples.
- Phospho-enrichment: Methods describe Fe-NTA enrichment for the endogenous samples.
- MS/MS tolerance in parameters.txt: 0.5 Da (ion trap), 40 ppm (TOF). Confirm the timsTOF and precursor settings before use.
- Label-free, data-dependent acquisition; 60 min gradients per Methods. Embedded .wiff method names indicate 135 min (J140319) and 120 min (K140727) gradients, which conflicts with the Methods for those runs.
