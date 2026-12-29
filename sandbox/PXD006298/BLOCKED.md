# PXD006298 - BLOCKED

**Project:** TMT-FASP-LC-MS analysis of human pediatric omental biopsies (omental arterioles from children
with stage 5 CKD, children on peritoneal dialysis and non-uremic controls). Bartosova et al., J Am Soc Nephrol
2018, doi:10.1681/ASN.2017040436 (PMC5748916).

## What the deposit contains
- 20 Q Exactive raw files, `M515-A01` to `M515-A10` and `M515-B01` to `M515-B10` (`-O261-T117-P6777-1.raw`).
- `combined.zip` (MaxQuant 1.5.7.4 `txt/` output and `experimentalDesignTemplate.txt`) and the FASTA.
- The record states TMT 10-plex, pooling after labelling, and 20 high-pH fractions.

## Why no SDRF is proposed
No source read assigns any of the ten reporter channels to a sample, group or pool.
- `experimentalDesignTemplate.txt` puts all 20 files in experiment `1`, fraction `1` (unedited template).
- `proteinGroups.txt` names the channels only `Reporter intensity 0` to `9`; `parameters.txt` and `summary.txt`
  name no samples.
- The first 2 MB of `M515-A01` (header and method text) showed no sample or channel names.
- The record describes 19 patients (8 CKD5, 5 PD, 6 controls); the paper abstract says n=6 per group. Either way
  ten channels cannot hold one patient each if the 20 files are fractions of one plex, so pooling or a subset
  was used and is not described in anything read.
- The paper is not open access: Europe PMC full text returned HTTP 500 and `supplementaryFiles` answered
  "not open access". BioStudies `S-EPMC5748916` lists two supplementary PDFs, but their download redirects to
  `ftp.ebi.ac.uk`, which this session's network settings refuse. They were not read.
- ArrayExpress `E-MTAB-5695` is the microarray arm of the study; its sample table is on the same refused host.

## What would unblock it
1. Read the paper's Methods and `ASN.2017040436SupplementaryData1.pdf` / `2.pdf`
   (BioStudies S-EPMC5748916) from a network that can reach them; or
2. ask the submitters for the TMT10 channel table (channel to sample or pool, with pool members and group),
   and confirm that the 20 files are the fractions of a single plex.

## Verified technical values for a later annotation
Instrument Q Exactive (raw header); MaxQuant enzyme Trypsin/P (`summary.txt`); fixed Carbamidomethyl (C),
variable Oxidation (M) and Acetyl (Protein N-term) (`summary.txt`); FTMS MS/MS tolerance 20 ppm
(`parameters.txt`); reporter-ion MS2 quantification; TMT 10-plex (record).
