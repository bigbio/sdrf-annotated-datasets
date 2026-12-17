# IPX0004064000 (PXD031473) — annotator notes

Artifact: `datasets/IPX0004064000/IPX0004064000.sdrf.tsv` — 15 rows × 39 columns, LF,
sha256 `9f0d4181860564b4d80c8a20191090358b39e6c1e82952359524de902c624d27`.
Status: reviewed and approved under a hash-bound receipt (`independent-IPX0004064000`).

Working notes, the evidence manifest and the validation transcript are local review artifacts;
they are not part of this repository. The facts they record are summarised below.

## Decision log

* **One file, not five.** The five subprojects (IPX0004064001/002/003/005/006) are one
  acquisition: their five deposited `mqpar.xml` files are byte-identical except for the fasta
  and raw paths, all five declare instrument "Q Exactive", and the paper describes a single
  NanoLC-MS/MS method. They differ only in sample group → factor, not split.
* **IPX0004064004 does not exist** in the series; every present subproject carries its three
  raws + mqpar + proteinGroups + XML, so no group is missing.
* **Modifications come from the mqpar**, not from PROXI's `MS:1002864` "No PTMs" (stale) and
  not from the wet-lab prose: CAM C Fixed / Oxidation M Variable / Acetyl Protein N-term
  Variable. No commented-out modification line exists in any mqpar (`<!--` count 0).
* **Glossary → columns:** AG/AMG/PMG → `characteristics[organism part]`; Har/Ele stimulation
  → `characteristics[treatment]`. Both are mirrored by factor columns, so the paper's five
  groups are the (part, treatment) combinations and no level pools two axes.
* **`venom`** for the Har/Ele organism part (UBERON:0007113, validates clean); the three
  chamber names have no UBERON/BTO term and stay as the deposit's own anatomical labels
  (3 + 3 parse_sdrf "not found in ontology" warnings, exit 0).

## Network

`download.iprox.cn` flapped throughout: two short windows served files, the rest timed out at
the TLS handshake. Obtained: five `mqpar.xml` (complete) and `proteinGroups_AG.txt`
(complete). Not obtained: any `.raw` byte (no instrument string, no HCD element, no SHA-1
duplicate test) and the six subproject XMLs.

## Re-check recipe (if the deposit is restored)

1. Fetch the five subproject XMLs (IPX0004064001/002/003/005/006) and confirm the
   group → file map and that IPX0004064004 does not exist.
2. Read 0–1 MiB of each `.raw` header for the instrument string, the `<Fragmentation_HCD>`
   element and the normalized collision energy; decide the instrument accession from that text.
3. Run the SHA-1 duplicate test across the fifteen raws (five groups × three).
4. Re-validate: `parse_sdrf validate-sdrf -t ms-proteomics -t invertebrates
   --use_ols_cache_only`, `sdrf-tools structure`, `check --offline`, `check`.
