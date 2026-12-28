# PXD017540 - blocked

Reason: no-channel-map - the publication does not say which animal is in which channel of which of the two TMT sets (bjhb1, bjhb2).
Unblock: the submitter states, for each of bjhb1 and bjhb2, the sample in every TMT channel (including what, if anything, was in 128C, 129N, 130N and 131), and supplies or accounts for the missing file bjhb2_5.

## What the sources say

- Design (PMID 32365127, doi:10.1371/journal.pone.0231168): six postpartum Sprague-Dawley rats, mammary gland, 24 h after infusion of PBS (blank, n=3) or Staphylococcus aureus Newbould 305 (ATCC29740; challenge, n=3).
- The only channel statement, quoted from Methods: "The samples were labeled as follows: Blank-1 and Blank-2, TMT10-127C; Blank-3 and Challenge-1, TMT10-129C; Challenge-2 and Challenge- 3, TMT10-128N."
- Each listed channel names two animals. The deposit has two run sets, bjhb1 (2019-07-03) and bjhb2 (2019-07-04), but the paper never assigns either member of a pair to a set. For 129C the two members are in different groups (Blank-3 or Challenge-1), so even the condition of that channel is unknown in each set. Taking the first-named animal to be in bjhb1 would be an assumption.
- The deposited search output names the quantification method "TMT 10plex(-126,127N,130C)", which leaves seven channels. The paper accounts for three per set.
- Supplementary file S1 is an ARRIVE checklist and holds no sample table. The deposit holds no design file, msf or pdResult; no reporter intensities were seen in the sampled parts of the pep.xml.

## Other findings for the submitter

- 20190703_TMT_10_120min_Cf11HK_bjhb1_11.raw has the same SHA-1 and size as bjhb1_1.raw and is not in the search's file list.
- 20190704_TMT_10_120min_Cf11HK_bjhb2_5.raw is in the search's file list but not in the deposit. bjhb2_2.raw is much smaller (38 MB) than the other runs.
- The paper's data-processing text mentions Mascot and a bovine SwissProt database; the deposited pep.xml shows Proteome Discoverer 2.2 with SequestHT against a rat UniProt FASTA.
- The PRIDE record's disease (breast cancer) and organism part (stem cell) do not match the study.
