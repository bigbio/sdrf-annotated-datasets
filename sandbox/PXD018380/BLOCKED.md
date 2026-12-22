# PXD018380 annotation blocked

PXD018380 (Meltome / thermal proteome profiling of Geobacillus thermoleovorans ARTRW1, TUBITAK UME; Oztug et al., OMICS 2020, PMID 33085568, DOI 10.1089/omi.2020.0115) is a TMT thermal proteome profiling (TPP) study on a Q Exactive HF-X (PX record), taxon NCBITaxon:33941. The PRIDE FTP folder holds 10 RAW files: `Lysate-TMT_2`, `_3`, `_4`, `_5`, `_6` and `Lysate-TMT_2_1` to `_5`. Two result sets (mzid) are deposited: `Lysate-TMT_12.mzid.gz` maps to the first five RAW files and `Replicate2_result.mzid.gz` to the `_2_1`..`_2_5` files (from README.txt). Which file is which fraction or temperature set is not stated.

The channel -> temperature map and the run -> sample key are not available:
- **PX record / PRIDE README:** no sample or channel metadata; the PX record says the publication is pending, and the README lists only file IDs and result mappings.
- **TMT plex:** not stated in the record. The search modifications list TMT6plex (UNIMOD:737), so TMT6/10-plex is suspected, but which plex and which temperature each reporter carries is unknown.
- **Paper:** PMID 33085568 is not open access (not in Europe PMC/PMC, no full text, no supplement), so the Methods and the temperature gradient could not be read. A Europe PMC search for the accession "PXD018380" returned 0 hits.
- **Deposited files:** only raw, mzML, mzid and generated mgf/mzTab; no sample sheet, no mqpar or PD study file.

**Evidence checked:** ProteomeCentral PROXI full record, PRIDE FTP listing and `generated/`, README.txt, Europe PMC search (accession and title keywords).

**To unblock:** the temperature -> TMT channel layout (and whether runs 2..6 / 2_1..2_5 are fractions or replicates) from the authors or the full OMICS paper; optionally the mzTab/mzid headers (gz, not read here) might hold a channel->sample table.
