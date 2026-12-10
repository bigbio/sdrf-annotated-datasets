# PXD033611 SDRF annotation report

## Study
Global analysis of neuropeptides in cestodes identifies Attachin, a SIFamide homolog, as a stimulant of parasite motility and attachment (Preza M, Van Bael S, ... Koziol U; J Neurochem 2022;162(6):467-482; DOI 10.1111/jnc.15654, PMID 35689626). Paper is NOT open access (Europe PMC inPMC=N, subscription); Methods taken from the PRIDE sample/data processing protocols only. The PX v2 record lists only the PXD DOI as publication; the paper was identified from the PRIDE reference line and the PX v1 history (DOI 10.1111/JNC.15654). The paper text could not be read, so citation of PXD033611 in it is unverified.

## Scope, evidence and decisions
sandbox: 6 rows x 33 cols (6 raw files, label-free, 1 fraction). Templates: ms-proteomics v1.1.0 + invertebrates v1.1.0 (no flatworm template; invertebrates is the generic non-vertebrate organism template).

Deposited vs annotated: PROXI file list (re-derived, saved in scratch) has 6 raw files: Hm_adult_180719, Hm_adult_181205, Hm_scolex_180418, Hm_scolex_180719, Hm_Pool_1, Hm_Pool_2; all 6 annotated. Also deposited: 6 mzid.gz, mgf peak lists (not used in comment[data file]), fasta, checksum.txt. PRIDE FTP folder not opened.

Samples (STATED, PRIDE protocol): five samples "adult 1" (one full adult worm with eggs), "adult 2" (ten adults without gravid segments), "scolex 1" and "scolex 2" (pools of anterior ends of 9-12 worms: scolex, neck, first segments), "general pool" (full adults + anterior ends, ~1 g). Q Exactive, Dionex UltiMate 3000, 75 min gradient, DDA Top10, MS1 70k, 400-1600 m/z, MS2 17.5k, NCE 25, HCD. PEAKS X+ 10.5, 10 ppm / 0.04 Da, enzyme none / unspecific; variable Oxidation M, pyroGlu E (-18.01) and Q (-17.03), C-term amidation (-0.98), half disulfide on Cys (-1.01).

INFERRED: raw file to sample mapping. Nothing deposited links the five sample names to file names. Files named adult/scolex x two dates are mapped one run each to an adult/scolex sample, but which date is "adult 1" vs "adult 2" (and scolex 1 vs 2) is unknown, so source names are run-based (adult_180719 etc.), not adult 1/2. Hm_Pool_1/2 are assumed two technical replicates of the single general pool (technical replicate 1 and 2); they could instead be separate injections of other samples. Mapping to the 5 samples is thus not resolvable from stated evidence.

Mods: the PEAKS search outputs (mzid) were not opened; modifications come from the Methods text via the PRIDE protocol, so the search settings were not verified against deposited results. UNIMOD ids verified in OLS: 35 Oxidation, 27 Glu->pyro-Glu, 28 Gln->pyro-Glu, 2 Amidated, 374 Dehydro (H(-1), the half-disulfide -1.01). PP/TA for pyroGlu are written as N-term + residue; the N-terminal restriction is an assumption from "N-terminal pyroglutamation".

Ontology (verified live in OLS): NCBITaxon:85433 Hymenolepis microstoma; BTO:0001489 whole body and UBERON:0015119 scolex exist (characteristics hold bare labels); adult = EFO:0001272; PRIDE:0000627 DDA; MS:1001911 Q Exactive; MS:1000422 HCD; MS:1001956 unspecific cleavage.

## Values left not available / not applicable
- strain or breed: not available (strain not stated in PRIDE text).
- disease: not applicable (parasite worms from infected hosts; infection is not the studied variable; validators pass).
- reduction/alkylation reagent: not applicable (protocol has no reduction/alkylation; peptidomics, native peptides; no Carbamidomethyl searched). Unsure whether the omission is merely unreported.
- organism part: adult and pool rows = whole body (adult 2 lacks gravid segments, pool is adults plus anterior ends, so loose); scolex rows = scolex (samples are anterior ends including neck and first segments, so loose). Host species and mouse infection details are not stated.
- developmental stage adult for all, including pool (adults + anterior ends, stated as adults).
- No pooled sample / sample type columns; no fractionation.

## Conflicts
PRIDE organism parts (BTO scolex + whole body) agree with protocol. PX instrument Q Exactive agrees with protocol; raw headers not read.

## Review status
pending
