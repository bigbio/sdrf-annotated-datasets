# Contributing to sdrf-annotated-datasets

Thank you for helping improve public proteomics metadata. This repository holds
**SDRF annotations** for ProteomeXchange (and related) datasets. The **SDRF
specification** itself lives in
[`bigbio/proteomics-sample-metadata`](https://github.com/bigbio/proteomics-sample-metadata).

## Who this is for

Contributions are welcome from:

- Community annotators and tool authors
- Members of the **SDRF / HUPO-PSI** ecosystem
- **ProteomeXchange** partners and curators interested in **re-annotation** of
  public experiments

The goal is to advance **consistent, validated** sample-to-data metadata so
datasets can be reused, integrated, and reprocessed with less ambiguity.

## Repository layout

Add or update files under:

```text
datasets/{ACCESSION}/{ACCESSION}.sdrf.tsv
```

Use the public accession as the folder name (`PXD…`, `MSV…`, `PMID…`, etc.). If a
project needs more than one SDRF file, keep them under the same accession folder
and use descriptive suffixes (see existing examples).

## Sandbox (`sandbox/`)

If an accession is **not yet valid** (for example it fails `parse_sdrf
validate-sdrf`, or the file is an empty placeholder), keep it under **`sandbox/`**
instead of `datasets/` until it is fixed. See [`sandbox/README.md`](sandbox/README.md).
CI only blocks merges on validation failures under **`datasets/`**.

## Pull request workflow

1. **Fork** this repository and create a branch from `dev` (or `main` if that is
   the integration branch you are targeting).
2. Add or edit SDRF files only under `datasets/`.
3. **Validate locally** before opening a PR (same command CI uses):

   ```bash
   pip install --upgrade "git+https://github.com/bigbio/sdrf-pipelines.git@main"
   parse_sdrf validate-sdrf --sdrf_file "datasets/YOUR_ACCESSION/YOUR_FILE.sdrf.tsv" --use_ols_cache_only
   ```

4. Add or update the SDRF's **evidence manifest and provenance record** (see
   [Evidence and provenance files](#evidence-and-provenance-files)).
5. Open a **pull request** with a short summary of the dataset, what changed, and
   how you validated it (manual review, tool output, etc.).
6. CI will re-run validation on changed `.sdrf.tsv` files using **sdrf-pipelines
   from GitHub `main`**, and check the evidence manifest and provenance record.

## Sandbox entries

Every new folder under `sandbox/` needs a `BLOCKED.md` that says why it is not in
`datasets/`. Put these two lines within its first 10 lines:

```markdown
# PXD000001 - BLOCKED

Reason: no-channel-map
Unblock: a table from the submitter that assigns each TMT channel to a sample
```

`Reason:` takes one code, or several separated by commas:

| Code | Meaning |
| --- | --- |
| `no-sample-map` | runs cannot be assigned to samples |
| `no-channel-map` | label channels (TMT, iTRAQ, SILAC) cannot be assigned to samples |
| `replicates-unknown` | biological or technical replicates cannot be established |
| `metadata-missing` | a required value has no source (enzyme, organism part, ...) |
| `files-missing` | the deposit lacks the data files the SDRF would list |
| `not-ms-proteomics` | not a mass spectrometry proteomics study |
| `duplicate` | the same runs or study are already annotated |
| `failed-review` | the independent review did not pass |
| `validation-error` | parse_sdrf or a corpus rule rejects the file |
| `other` | none of the above; explain in the text |

`Unblock:` names, on one line, what would let someone finish the dataset. Below
the header, write what was checked and what is already established, as freely as
you like. A draft SDRF and its evidence and provenance files may sit next to the
note, but none of them replaces it.

CI checks folders that a pull request creates; folders that are already on `main`
are not affected.

## Evidence and provenance files

A pull request that adds or modifies `datasets/{ACCESSION}/<stem>.sdrf.tsv` must
add or update two files next to it, with the same stem:

| File | What it holds |
| --- | --- |
| `<stem>.evidence.json` | The **evidence manifest**: the public sources (PX record, publication, raw file headers) and the claims they support. |
| `<stem>.provenance.json` | The **provenance record**: an append-only list of the steps that produced, reviewed and changed the SDRF, with the actor of each step and the SDRF's content digest before and after it. |

For `datasets/PXD000001/PXD000001-tmt.sdrf.tsv` the stem is `PXD000001-tmt`, so
the files are `PXD000001-tmt.evidence.json` and `PXD000001-tmt.provenance.json`.
SDRFs already on `main` without these files are not affected until a pull request
changes them. `sandbox/` is exempt. The SDRF and both files must be regular files
committed in place, not symbolic links. Renaming `<stem>.sdrf.tsv` to `<stem>.sdrf`
(or back) keeps the stem: the record still has to continue the published one.

### How to produce them

Both files are written with the `sdrf-tools` command from
[sdrf-skills](https://github.com/bigbio/sdrf-skills):

```bash
pip install "git+https://github.com/bigbio/sdrf-skills.git@main"
```

- The **sdrf-skills annotation workflow** writes both files; its contribution step
  copies them into this repository with the SDRF.
- **The evidence manifest** follows the schema that
  `sdrf-tools schema-check --print-schema evidence-manifest` prints. Set its
  `artifact_sha256` to the output of `sdrf-tools digest <file.sdrf.tsv>` for the
  final file, and check it with `sdrf-tools schema-check <stem>.evidence.json`.
- **The provenance record** is written only by `sdrf-tools provenance append`.
  Never edit it by hand, and never remove or rewrite an entry: an update must
  keep every entry of the published record and append new ones.

### Correcting a dataset

A person can correct a dataset later, for example after feedback from the
original authors. Edit the SDRF and record the change with one command, using
your GitHub handle as the name. In your fork, do the one-time setup first (skip
what you already have):

```bash
# one time: the sdrf-tools command and the upstream remote
pip install "git+https://github.com/bigbio/sdrf-skills.git@main"
git remote add upstream https://github.com/bigbio/sdrf-annotated-datasets.git

# each correction
git fetch upstream
F=datasets/PXD000001/PXD000001.sdrf.tsv
git show upstream/main:"$F" > /tmp/published.sdrf.tsv
# ... edit the SDRF ...
sdrf-tools provenance append "$F" --step manual-edit \
  --actor-kind human --actor-name <your-github-handle> --role maintainer \
  --diff-from /tmp/published.sdrf.tsv --note "<what changed and why>; see the PR description"
git add "$F" "${F%.sdrf.tsv}.evidence.json" "${F%.sdrf.tsv}.provenance.json"
```

Then commit those three files and open the pull request, and explain in its
description where the information comes from (an email from the authors, a
corrected table, ...).

- `append` sets the evidence manifest's `artifact_sha256` to the new digest. A
  dataset without sidecars gets both files from the same command: the record
  starts from the published SDRF, and a minimal evidence manifest names the PR
  description as its source and quotes your `--note`.
- No review entry is needed: a maintainer's approval of the pull request reviews
  your correction. CI notes that the final content has a person's edit that no
  review entry covers, and `sdrf-tools provenance summary` does not count it as
  independently reviewed.
- `--actor-kind human` means you edited the file yourself. An edit made by an agent,
  even at your request, is recorded with `--actor-kind agent` and needs a review.
- Edited the SDRF again after `append`? Restore the sidecars
  (`git checkout upstream/main -- <the two .json files>`, or delete them if
  `main` has none) and run the same `append` again: one entry for all your edits.
- Optional, the check CI runs (the record file is empty when `main` has no
  record for the SDRF; the check then runs without it):

  ```bash
  git show upstream/main:"${F%.sdrf.tsv}.provenance.json" > /tmp/published.provenance.json 2>/dev/null
  sdrf-tools provenance check "$F" --evidence "${F%.sdrf.tsv}.evidence.json" --require-review \
    --base-sdrf /tmp/published.sdrf.tsv --base-record /tmp/published.provenance.json
  ```

#### Another PR changed the same dataset

If another pull request on the same dataset was merged first, both sidecars
conflict. Never merge the JSON by hand: take `main`'s sidecars and append again.

```bash
git fetch upstream && git merge upstream/main
git checkout upstream/main -- "${F%.sdrf.tsv}.provenance.json" "${F%.sdrf.tsv}.evidence.json"
# re-apply your edit to the SDRF (resolve its conflict), then:
git show upstream/main:"$F" > /tmp/published.sdrf.tsv
sdrf-tools provenance append "$F" --step manual-edit ... --diff-from /tmp/published.sdrf.tsv --note "..."
git add "$F" "${F%.sdrf.tsv}.evidence.json" "${F%.sdrf.tsv}.provenance.json"
```

Then commit, and run the check above with the new published files. Rebasing
instead of merging works the same way: at every stop that touches the dataset,
take `main`'s sidecars with the same `git checkout upstream/main -- ...` line
and append again.

### Other changes need a review

Changes by an agent or a pipeline (annotate, revise, bulk-update, or a manual-edit
with `--actor-kind agent`) need an **independent review** of the final content:
someone other than the producer, a person or a review agent such as the
sdrf-skills adversarial review, checks the final SDRF and records it:

```bash
sdrf-tools provenance append "$F" --step review \
  --actor-kind human --actor-name <reviewer-handle> --role reviewer --verdict PASS --independent
```

A review that reports findings (`--review-report` or `--findings`) leaves them
open until a later step addresses them (`--addresses ENTRY:FINDING=fixed`).

Before you open the pull request, run the check CI runs (pass the published files
as the base when you update an SDRF; see "Correcting a dataset" for the commands). Name both sidecars explicitly, as CI does:
without `--evidence`, the check skips a missing evidence manifest instead of failing.

```bash
sdrf-tools provenance check "$F" --record "${F%.sdrf.tsv}.provenance.json" \
  --evidence "${F%.sdrf.tsv}.evidence.json" --require-review \
  [--base-sdrf /tmp/published.sdrf.tsv] [--base-record /tmp/published.provenance.json]
```

### What CI checks

The **SDRF provenance** workflow (`.github/workflows/sdrf-provenance.yml`) runs on
every pull request that touches `datasets/`. For each SDRF the pull request adds or
modifies, and for each SDRF whose sidecar it adds, modifies or deletes, it runs
`sdrf-tools provenance check --require-review` with the evidence manifest and, for an
update, the base branch's SDRF and record. It fails when:

- either sidecar is missing;
- the last entry of the record does not match the committed SDRF;
- no independent PASS review by a reviewer covers the final content, or a blocker or
  important finding is still open. Only stamp entries and manual-edit entries by a
  person (`--actor-kind human`) may follow that review; an update that adds only such
  entries to the published SDRF needs no review entry (see "Correcting a dataset");
- an update does not start from the published SDRF, or does not keep every entry of
  the published record;
- the evidence manifest does not pass its schema, or its `artifact_sha256` is not the
  SDRF's digest;
- an SDRF is deleted but its sidecars are not, a sidecar has no SDRF with its stem, or
  `<stem>.sdrf` and `<stem>.sdrf.tsv` both exist and would share one record.

The job summary lists each SDRF with its result.

### The `provenance-exempt` label

Maintainers can label a pull request `provenance-exempt` to skip this check, for
bulk updates such as spec remaps across many datasets. Only users with triage or
write access can add labels. Where an SDRF in such a pull request already has a
provenance record, append a `bulk-update` entry to it
(`sdrf-tools provenance append ... --step bulk-update --actor-kind pipeline --role maintainer`):
otherwise the next pull request that changes the dataset fails, because the
published record no longer matches the published SDRF.

## Human and agentic contributions

Manual curation and automated or **agent-assisted** annotation are both welcome.
For **agentic annotation**, prefer **[sdrf-skills](https://github.com/bigbio/sdrf-skills)**
as the main environment: it bundles the recommended agent skills, editor/coding
assistant rules, and repeatable workflows on top of `sdrf-pipelines` validation.

If a contribution was produced or assisted by an LLM or other agent:

- Prefer **small, reviewable** pull requests (one accession or a coherent batch).
- **Cite sources** in the PR description (repository record, publication, PX
  landing page) so reviewers can verify organism, condition, and file mapping.
- **Do not invent** sample identifiers or file names: align rows with the actual
  record in the public archive.
- Run **`parse_sdrf validate-sdrf`** locally and fix errors before opening the PR.
- Ship the **evidence manifest and provenance record** with the SDRF, and record
  the agent's model as the runtime reports it (see
  [Evidence and provenance files](#evidence-and-provenance-files)).
- If ontology or term choices are uncertain, say so explicitly and prefer terms
  that match the **published** experiment description.

See [README.md](README.md) for a concise “agentic annotation” checklist.

## Code of conduct

Be respectful and constructive. For substantive specification debates, use the
[proteomics-sample-metadata issue tracker](https://github.com/bigbio/proteomics-sample-metadata/issues).

## License

By contributing, you agree your contributions are licensed under the same terms
as this repository ([LICENSE](LICENSE)).
