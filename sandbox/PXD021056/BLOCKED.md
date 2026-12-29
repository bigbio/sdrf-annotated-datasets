# PXD021056: held draft, do not use

This SDRF failed its second review.

About 24 Waters runs (in the range W32487MP to W32574MP) carry the wrong spot number in `assay name`. The labels copy the raw header faithfully, but the deposited Mascot results identify the proteins of another spot in Table_1, mostly the preceding one. The Bruker runs and the first 11 Waters runs agree with Table_1.

Fix: assign the spot from the identifications and record a conflict, or drop the `spot<N>_` prefix for those files and record an unresolved conflict; rewrite the limitation about spots 315, 623 and 1124. Then review again.
