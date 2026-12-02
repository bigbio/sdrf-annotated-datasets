# PXD004550 SDRF annotation report

## Study
Arabidopsis, protein turnover, plastid, leaf growth and development - 15N progressive labelling. Li L, Nelson CJ, Trosch J, Castleden I, Huang S, Millar AH. "Protein Degradation Rate in Arabidopsis thaliana Leaf Growth and Development", Plant Cell 2017;29(2):207-228, PMID 28138016, DOI 10.1105/tpc.16.00768. The paper cites PXD004550 (15N progressive labelling; PXD004549 = relative abundance experiment). Paper text was read from a scispace.com copy of the PDF (not in PMC/Europe PMC); supplementary data are on Dryad 10.5061/dryad.q3h85 (listing only).

## Scope, evidence and decisions
sandbox 360 rows x 34 columns (360 mzML = 30 samples x 12 gel pieces). Templates ms-proteomics v1.1.0 + plants v1.1.0, declared on every row. parse_sdrf: OK for each template (structural only; the OLS cache is not installed here, so ontology checks were not run by the tool; accessions were checked live in OLS by hand). sdrf_review.py gate: [OK] with advisory "360 peak_list_data_file".

Deposited vs annotated: FTP listing + README.txt (IDs 0-719) = 360 `.mzML` + 360 Mascot `.dat` + README.txt. No vendor files (.d) are deposited (PRIDE protocol: 360 Agilent .d converted with msconvert to mzML, then TPP to mgf, Mascot .dat). All 360 mzML are annotated, one row each (one file = one gel piece of one sample; no multiplexing - 15N is metabolic labelling, so no channel map is needed). The `.dat` files are search outputs of the same runs and are not listed as data files. One file name is irregular: `F8_1DL5R1d.mzML` (no plain `F8_1DL5R1` exists); kept verbatim and mapped to sample 1DL5R1, fraction 8.

Run-name key (PARTLY INFERRED): file = `F<gel piece 1-12>_<sample>`. Paper Methods state leaves 3, 5 and 7 harvested after 1, 3 and 5 days of 15N, three biological replicates each (27 labelled samples), four same-numbered leaves pooled per replicate, plus unlabelled T0 samples ("three unlabeled leaf samples" analysed). Sample code `<d>DL<l>R<r>` is read as d = days of labelling (1,3,5), l = leaf number (3,5,7), r = replicate (1-3); this fits the 3x3x3 design exactly but the paper does not spell out the file-name code, so it is INFERRED. `14NG`, `14NG1`, `14NG2` = the three unlabelled (natural-abundance 14N) samples; which leaf they are is not stated.

Fractions: 12 SDS-PAGE gel pieces per lane (stated), `comment[fraction identifier]` = gel piece number F1..F12 from the file name (the F prefix is inferred to be the gel piece), fractionation method SDS PAGE (PRIDE:0000568).

Key values (stated unless marked): organism Arabidopsis thaliana, Col-0, organ leaf, hydroponic modified Hoagland medium, 16 h light/8 h dark 22 C, plants 21 d old at leaf production stage 1.10 at T0; digestion in-gel trypsin; reduction tributylphosphine, alkylation iodoacetamide; Agilent 6550 Q-TOF with nano-LC chip; Mascot 2.3, 100 ppm MS / 0.5 Da MS/MS, 1 missed cleavage, variable oxidation (M) and carbamidomethyl (C). Label: labelled samples `15N` (PRIDE:0000620); unlabelled 14N samples `label free sample` (MS:1002038). Treatment/sampling time: labelled = "15N progressive labelling" at 1/3/5 day, unlabelled = untreated at 0 day. Factor values: sampling time, leaf number.

## Values left not available / not applicable
- comment[dissociation method] = not available: not stated (Q-TOF, probably CID, but not stated).
- factor value[leaf number] for the three 14NG samples = not available (leaf not stated).
- characteristics[disease] = normal (healthy wild-type plants; assumption by design, no disease concept in a plant stress-free growth study).
- No `not applicable` used.

## Conflicts and open points
- Instrument: PX/PRIDE record says "6520A Quadrupole Time-of-Flight LC/MS"; the paper and the submitter's PRIDE protocol both say Agilent 6550 QTOF. Annotated 6550 iFunnel Q-TOF LC/MS (MS:1002783); "iFunnel" is implied by model number, not stated. No raw .d is deposited, so the file header could not be read.
- comment[data file] = `.mzML`: only converted peak lists are deposited (no vendor RAW); the BigBio gate gives an advisory for this. No vendor file name exists to cite; do not invent one.
- Mascot parameters taken from the paper Methods; the deposited Mascot `.dat` headers (about 100 MB each) were NOT opened, so the search modifications are not confirmed from the deposited search. Carbamidomethyl is recorded as Variable as the Methods state it, although the proteins were chemically alkylated with iodoacetamide (PX record lists "iodoacetamide derivatized residue" and "monohydroxylated residue", consistent with this). 15N was not a search modification (quantified with an in-house script).
- Developmental stage: "LP.10 ten leaves visible stage" (PO:0007103) is the stated stage 1.10 (Boyes) at the start of labelling; leaves were harvested 1-5 d later, so it is exact only for T0. Template examples list EFO terms; PO:0007103 is also imported into EFO/FLOPO/TO.
- Reduction reagent tri-n-butylphosphine is only found in MeSH (MESH:C043255); no PRIDE/MS term exists, so the column's pride/ms ontology preference is not met (warning-level).
- Label semantic: PRIDE "15N" does not distinguish progressive partial labelling from complete labelling; each labelled sample contains old (14N) and newly labelled peptides.
- Biological replicate for 14NG/14NG1/14NG2 = 1/2/3 by file-name order (INFERRED).
- The paper mentions nine unlabelled T0 samples; only three unlabelled samples are deposited here.

## Stated vs inferred
Stated: organism, ecotype, leaf organ, growth conditions, design (leaves 3/5/7, 1/3/5 d, 3 replicates), digestion, reduction/alkylation reagents, 12 gel pieces, Mascot tolerances and variable mods, instrument family 6550. Inferred: sample-code decoding (days/leaf/replicate), fraction = F number, 14NG sample order, leaf of unlabelled samples, iFunnel, label term choice, disease = normal.

## Review status
pending
