# PXD025592

Reason: no-sample-map. No source read says which genotype or treatment gel any of the 42 excised spots came from.
Unblock: submitter (or a curator with access to the article and supplement) provides a table of spot file, gel genotype, treatment and replicate, and resolves the duplicated S24/S32 spectrum.

Study: pearl millet (Pennisetum glaucum), genotypes IC 325825 and IP 17224, control vs 150 mM NaCl, 2-DE spots analysed by MALDI-TOF/TOF (ultraFlex) and Mascot.

Checked: PRIDE record and file list; all 42 .dat and 42 .mzXML files (headers, search parameters, parent file paths, peak data duplicates); Europe PMC record; Europe PMC supplementaryFiles (404); figshare search by article DOI (no result).
Not read: the article (subscription) and its supplement; the Authorea preprint (HTTP 403, not retried).

Other problems:
- S24.mzXML and S32.mzXML are the same spectrum.
- S27_2_.mzXML and S71_2_.mzXML come from acquisition folders naming spots 24(ii) and 72.
- One scan per spot is deposited although Mascot searched multi-query peak lists.
- S17 and S64 were searched with settings differing from the PRIDE protocol.

No SDRF was drafted, so there is no provenance record.
