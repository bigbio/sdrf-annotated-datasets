# PXD064653 - BLOCKED (independent review not passed)

Nine FLAG affinity purifications of SDHAF2-FLAG from HEK293T SDHAF2 knockout cells: 0, 15 and 45 ng/mL doxycycline, three biological replicates each. The draft validates with `parse_sdrf`.

## Why blocked
- Two independent reviews failed. The first asked for FAD on histidine (UNIMOD:50) as a variable modification because the paper names it. The second found it unsupported for these nine runs.
- The paper combines FAD with an inclusion list on an Orbitrap Ascend. The nine raw files are Orbitrap Exploris 480 runs without an inclusion list, and the PRIDE protocol of this record does not mention FAD. No parameter file is deposited.
- This draft leaves FAD out and records the disagreement as an unresolved conflict. It has not been reviewed again.

## What would unblock it
- A MaxQuant parameter file or a statement of the authors, or a new independent review of this draft.
