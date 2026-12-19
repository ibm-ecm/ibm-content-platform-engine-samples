# AGENTS.md — IBM Content Platform Engine Samples

Public sample projects for extending IBM Content Platform Engine.

This file gives guidance to AI coding agents and contributors working in this repository. It is not
customer documentation; customers should follow the README in each sample.

---

## Product Overview

A collection of independent samples that customers and IBM field teams use as the starting point
for their own extensions. This repository carries a `LICENSE`, a `CHANGELOG.md` and a
`MAINTAINERS.md`. It is **published to customers**, so everything here is public.

Each sample is self-contained with its own README and, where relevant, its own build. There is no
repository-wide build.

This repository is mirrored between an internal GitHub repository and an external repository on the
public GitHub website. Treat everything committed here, including history, commit messages and PR
text, as publicly visible, whichever copy you are working in.

---

## Repository Layout

| Path | What lives here |
|---|---|
| `ContentEventWebhookReceiver/` | Sample Content Event Webhook Receiver web application — Gradle, builds a WAR; also demonstrates calling the Content Cortex GraphQL API |
| `CS-GraphQL-Schema/` | The GraphQL schema file defining the Content Cortex GraphQL API |
| `CS-GraphQL-javascript-samples/` | JavaScript samples against that API |
| `CSGraphQLAPIDeployScripts/websphere/` | Instructions and scripts for deploying the GraphQL API on traditional WebSphere |
| `CS-Deployment-API/` | Jupyter notebooks (`deploy_all.ipynb`, `deploy_select_cd.ipynb`) plus `config.py` and `demoutil.py` |
| `CS-MetadataDeployment/` | Metadata deployment sample |
| `ClamAVContentValidator/` | Content validation sample using ClamAV |
| `TextIndexingPreprocessor/` | Text indexing preprocessor sample |
| `MCP-Server-Resources/` | MCP server resources |
| `LicenseCompliance/` | Python CLI (`license.py`) that checks monthly content operation usage from UMS or ILMT servers against license entitlements |
| `MustGather/` | Diagnostic collection |
| `docs/` | Documentation published through GitHub Pages. Currently holds the Javadoc for the Content Event Webhook Receiver sample in `docs/ContentEventWebhookReceiver/`; other samples can add their own subdirectory in the future |

Note the naming history: **Content Cortex** was formerly **Content Services**, which is why
directories are prefixed `CS-`. Both names appear in the documentation.

---

## Non-negotiables — read before touching anything

### Everything here is public

- This repository is customer-facing and carries an open license. Never add internal hostnames,
  internal build or CI URLs, internal defect numbers, credentials or unreleased information.
- Sample code is copied into customer systems. It should be correct and safe by default, not
  merely illustrative — a sample that skips authentication or error handling teaches the wrong
  thing at scale.

### Samples are independent

- Each directory builds and runs on its own. Do not introduce a root build, shared dependency
  management or cross-sample imports. A customer should be able to take one directory and nothing
  else.

### The CHANGELOG is maintained by hand

- `CHANGELOG.md` uses Keep-a-Changelog form with an `[Unreleased]` section and dated releases.
  A user-visible change to any sample belongs in the changelog in the same PR.

### Each sample has its own README and that is the contract

- Customers follow the per-sample README, not this file. If behavior changes, the sample's own
  README changes with it.

---

## Build & Environment Setup

Per sample. `ContentEventWebhookReceiver/` uses its own Gradle Wrapper; `CS-Deployment-API/` is
Python and Jupyter. Start from the README inside the sample you are working on.

---

## Testing Protocols

There is no automated test suite. A sample is verified by running it against a real Content
Platform Engine object store, following its own README exactly as a customer would — including the
setup steps, since those are the part most likely to be wrong.

---

## Coding Conventions

- Clarity over cleverness. These are teaching artifacts; readable code that a customer can adapt
  beats concise code.
- Keep each sample idiomatic for its own language and stack rather than imposing consistency
  across the repository.
- Comments should explain why an API is called in a particular way — that is what a customer
  cannot infer.

---

## Security & Operational Boundaries

- See "Everything here is public" above for what must never be committed.
- Configuration files such as `CSServerInfo.properties` are templates. Never commit one filled in
  with a real environment.

---

## Commit & PR Rules

Commit messages, PR titles and PR descriptions are visible to customers. Write them for a reader
who has no access to IBM internal systems and no context beyond this repository.

- Update `CHANGELOG.md` in the same PR as any user-visible change.
- Update the affected sample's own README alongside behavior changes.
- Write a clear, self-contained commit message that says what changed and why. Do not rely on an
  internal reference to explain it.
- Do not reference internal Jira items, internal defect numbers, internal URLs or internal
  discussions in commit messages, PR titles, PR descriptions or code comments. If a public GitHub
  issue exists for the change, reference that instead. Where internal tracking is required,
  record it outside this repository.
- State in the PR how the sample was exercised, since CI cannot verify it.

---

## Stop Conditions for Agentic Tasks

Stop and ask a maintainer (see `MAINTAINERS.md`) before:

- Adding a repository-wide build or shared dependency configuration.
- Introducing dependencies between samples.
- Changing `LICENSE`, `MAINTAINERS.md`, or the structure of `CHANGELOG.md`.
- Renaming a `CS-` directory — the Content Services to Content Cortex rename is reflected in
  published documentation.
- Publishing anything that reveals internal infrastructure.
