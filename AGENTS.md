# Agent instructions (Cursor, Copilot, and similar)

Use this file together with `llms.txt` and `CONTRIBUTING.md`.

## Primary toolkit (agentic SDRF)

Use **[sdrf-skills](https://github.com/bigbio/sdrf-skills)** as the **default**
setup for agent-assisted annotation and validation (skills + assistant rules +
workflows). Follow its setup docs, then apply changes in this repository under
`datasets/` and confirm with `parse_sdrf validate-sdrf` as below.

## Scope

- **In scope:** `datasets/**/*.sdrf.tsv` with their `<stem>.evidence.json` and
  `<stem>.provenance.json`, `sandbox/**/*.sdrf.tsv` (WIP only), and doc/CI updates
  **only when asked**.
- **Canonical vs sandbox:** validated accessions belong in `datasets/`. If
  `parse_sdrf validate-sdrf` fails or the file is incomplete, use `sandbox/` (see
  `sandbox/README.md`) until it passes locally. A new
  `sandbox/` folder needs a `BLOCKED.md` with `Reason:` and `Unblock:` lines (see
  CONTRIBUTING.md, "Sandbox entries").
- **Out of scope:** Changing the SDRF specification or templates here; that belongs
  in [`bigbio/proteomics-sample-metadata`](https://github.com/bigbio/proteomics-sample-metadata).

## Claim datasets before annotating

Claim every dataset in [issue #8722](https://github.com/bigbio/sdrf-annotated-datasets/issues/8722)
before you start, so that two annotators do not work on the same one.

1. Check that it is not already in `datasets/`, `sandbox/`, an open PR (look at the
   changed files, not only the title) or an active claim on the issue.
2. Post one comment per batch: `CLAIM PXD000001 PXD000002`.
3. Re-read the comments. If two people claim the same dataset, the earlier active
   claim wins.
4. A claim expires 24 hours after it is posted, unless a PR for the dataset is
   open. Post `CLAIM` again before then to renew it.
5. Post `RELEASE PXD000001` if you give a dataset up.

If you cannot comment on the issue, ask the person you work for to claim for you.

## Required checks before suggesting a PR

1. Layout: `datasets/{ACCESSION}/{ACCESSION}.sdrf.tsv` (or same folder, extra
   `.sdrf.tsv` only when justified by the project).
2. Run validation:

   ```bash
   pip install --upgrade "git+https://github.com/bigbio/sdrf-pipelines.git@main"
   parse_sdrf validate-sdrf --sdrf_file "datasets/<ACCESSION>/<file>.sdrf.tsv" --use_ols_cache_only
   ```

3. Ship `<stem>.evidence.json` and `<stem>.provenance.json` next to every added or
   changed SDRF, and run the check CI runs (with `--base-sdrf` / `--base-record` set
   to the published files when you update an SDRF):

   ```bash
   F="datasets/<ACCESSION>/<file>.sdrf.tsv"
   sdrf-tools provenance check "$F" --record "${F%.sdrf.tsv}.provenance.json" \
     --evidence "${F%.sdrf.tsv}.evidence.json" --require-review
   ```

   Write the record only with `sdrf-tools provenance append`, record your model as
   the runtime reports it (or `unknown`), and never rewrite or remove an entry. See
   CONTRIBUTING.md, "Evidence and provenance files".
4. PR description must include **public evidence** (PX / PMID / repository URL)
   for sample and file mappings.

## Agentic annotation — do / do not

- **Do** keep edits minimal, accession-scoped, and aligned with archive metadata.
- **Do** prefer ontology terms and template columns consistent with the chosen
  SDRF template (`ms-proteomics` unless the dataset clearly needs another layer).
- **Do not** fabricate raw file names, replicate IDs, or sample relationships.
- **Do not** bulk-reformat unrelated accessions.
- **Do not** edit a provenance record by hand or remove its entries.

If uncertain, leave a comment in the PR for human reviewers instead of guessing.
