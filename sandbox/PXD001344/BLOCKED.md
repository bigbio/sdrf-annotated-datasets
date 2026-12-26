# PXD001344 - BLOCKED

## Reason
No SDRF can be written without inventing sample information.

1. The samples are not a single, ontology-describable biological material. They are gel bands from
   reconstituted acetylation reactions: recombinant, E. coli-produced substrates (RIPK, RIN4, AvrB3, and in
   the Scaffold session files also tomato-named LeRIPK/LeRIN4 and AvrPto/Pto) incubated with the
   Pseudomonas syringae acetyltransferase HopZ3 (active or C300A mutant, or substrate alone) and 13C- or
   12C-acetyl-CoA. Other experiments in the paper use in planta co-expression in Nicotiana benthamiana.
   The PRIDE record lists both Arabidopsis thaliana and Pseudomonas syringae and gives the organism part as
   "plant cell". No source states which organism, organism part or material belongs to each deposited raw file.
   The corpus rules forbid `not available` or a placeholder for organism part, and a single organism
   value would be a guess for a mixed in vitro reaction.
2. The run-to-sample map is only partly established.
   - qe1_2014feb12_06/08/10_jl3-a1/a2/a3 (RIN4 + active HopZ3 / + C300A / alone) and
     qe1_2014feb12_13/15/17_jl3-b1/b2/b3 (AvrB3 + active HopZ3 / + C300A / alone) can be read from the
     deposited result-file names. Even so, the paper does not say whether these particular runs were the
     in vitro (13C-acetyl-CoA) or the in planta preparations.
   - qe1_2013nov03_19b/23/27 (c13ac2/4/6; RIPK experiment 1) carry no sample label in any deposited file
     name. Assigning them to RIPK+HopZ3, RIPK+C300A and RIPK alone would rest only on the lane order of an
     undated gel slide, which is inference and not a stated mapping.
   - qe1_2013nov03_29/31 (c13ac7/c13ac8, "PhospoST", experiment 4) are "(-)"/"(+)" phospho-treatment
     variants; the Scaffold sample labels are only partly legible and do not give a clean mapping.
   - Each raw file produced two search outputs (Ac12KHST/Ac13KHST), which are search variants of one
     injection, not 12C and 13C samples.
3. Replication and design are not stated (no n, no statement of independent replicates).

## Evidence checked
- PRIDE project record, protocols and full file list (11 raw files, search .dat, mzid, mgf, mzTab, 4 Scaffold .sf3 files, FASTA, 2 gel slides).
- Paper PMID 26586425 / PMC4967551 (Europe PMC lookup returned 500; full text obtained from NCBI efetch), including its supplementary PDF (Supplemental Experimental Procedures) and the other supplementary files.
- Gel slides 130923_Greenberg_Gel2_HeavyAc_exp.pptx and 131220_JL3_Gel1.pptx (text and gel images).
- Experiment_4 Scaffold session (Exp4_RIPK_activeZ3_Phospo.sf3, SQLite container): sample labels are mixed with leftovers from unrelated projects. The other three .sf3 files and the Mascot .dat files were not read.
- Community repository listing could not be retrieved (GitHub listing truncated); `sdrf-tools fetch` failed twice with HTTP 500 from Europe PMC, so the record was gathered by hand from the PRIDE and NCBI endpoints.

## What would unblock it
- A statement from the submitters (or a deposited sample sheet) giving, for each of the 11 raw files, the reaction composition, whether it was in vitro (recombinant, expression host and species of each protein) or in planta, and the biological material to cite for organism part.
- Confirmation of which raw files correspond to RIPK experiment 1 conditions and to the (-)/(+) phospho conditions in experiment 4.
- Optionally the remaining .sf3 files read in full for MS-sample-to-raw mapping.
