# IPX0003646000 (PXD029554)

BLOCKED: the ten runs are fractions `Ed06GZL_bjhb1_1`…`_10` of one TMT experiment, and no source
gives the TMT channel-to-sample assignment. No SDRF is provided.

- iProX: IPX0003646000 — https://www.iprox.cn/page/project.html?id=IPX0003646000
- ProteomeXchange: PXD029554 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD029554
- Organism: Haloferax mediterranei ATCC 33500. Instrument: Orbitrap Exploris 480.
- Publication: none linked.

## What is known

- Ten raw files named `Ed06GZL_bjhb1_1.raw` … `_10.raw`, one PD `pep.xml`/`prot.xml` pair
  searched together (the pep.xml Workflow "Spectrum Files RC" lists all ten as one experiment).
- The pep.xml states reporter-ion quantification (TMT workflow), DDA with HCD, trypsin, 20 ppm /
  0.02 Da, carbamidomethyl C and TMT on N-term/Lys.
- Project description: proteomic response of H. mediterranei to salinity, with increased PHA and EPS
  production in a magnetic-field environment.

## Why blocked

1. **No channel → sample map.** A TMT experiment has one sample per channel; the deposit never says
   which channel is the control, the magnetic-field condition, or any salinity level a replicate
   belongs to. The file names are fraction numbers only.
2. **No design text.** The subproject has no summary, sample count, replicate or quantification
   fields; the project description names no groups or replicates.
3. **The search output cannot resolve it.** The PD exports carry reporter ratios, not sample
   labels, and no design file is deposited.

## What would unblock it

- The TMT plex design (channel → sample, group, replicate) and the fraction-to-run statement.
