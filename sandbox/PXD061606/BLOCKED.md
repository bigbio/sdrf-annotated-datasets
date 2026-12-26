# PXD061606 - BLOCKED (no TMT channel-to-patient map)

Thoracic aortic aneurysm vs control; plasma TMT (64 files, 8 batches x 8 fractions), exosome label-free and PRM files (246 raw). No SDRF was built.
The plasma msf StudyInformation table (read by range requests) confirms TMT 10plex, channels 126-131 for 8 batches, but every
sample name is empty ("230621_BatchN- - [channel]"). The Skyline PRM document names replicates by patient number with no
condition values. The paper (10.1016/j.carpath.2025.107785) is subscription only; only the abstract was read, no supplement.
The 47 GB EV msf was not read.
To unblock: the authors' TMT layout (batch, channel, patient) and the patient-to-group table.
