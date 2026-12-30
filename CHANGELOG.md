<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
NEURO-EVIDENCE-BENCH — repository governance and provenance
-->

# Changelog

## [Unreleased]

- Make documentation menus and page navigation operable by keyboard at narrow widths.
- Move repository validation tooling to Python 3.15.2 with an updated complete hash lock and verified workflow tool sources.
- Bind the package-url licence to its exact upstream release source when no installed licence file is available.
- Prepare input-free manual validation runs alongside main-push and pull-request checks.
- Add closed local repository metadata and independently bound acceptance policy.
- Add deterministic infrastructure diagnostics, finite strict JSON input and real CLI tests.
- Configure isolated, hash-locked Python development tooling.
- Record architecture-only scope without declaring benchmark execution support.
- The open Dependabot updates are adopted: the development lock moves coverage to 7.17.3, markdown to 3.11.3, mkdocstrings-python to 2.0.11, ruff to 0.17.6 and uv to 0.13.9; the workflows pin astral-sh/setup-uv at v10.4.0 and github/codeql-action at v4.39.5; CI installs uv 0.13.9, the locked version. The dependency and workflow receipts record what moved, and every pinned digest follows the changed files.
- Title the archive record "SC NEUROMORPHIC COMPUTING SYSTEMS Neuro Evidence Bench", so it names the group the repository belongs to; only the title changes.
- The development lock moves filelock from 4.2.7 to 4.3.0, which fixes the 30 security advisories pip-audit reports for 4.2.7 (filelock is a development tool dependency). The dependency receipt records what moved, and every pinned digest follows the changed files.
- The README shows the repository's header image, one badge block (CI, GitHub Sponsors, Buy Me a Coffee, the licence, REUSE, OpenSSF Best Practices), the group map linking `docs/ecosystem.md`, the page the group shares, a Standards section, and the PROTOSCIENCE, ANULUM and Fortis Studio logos at fixed heights; the brand marks are kept in `docs/assets/brand/`. `COMPLIANCE.md` and `PRACTICES.md` state, from measured facts, the standards and practices the repository implements and those planned.
- The brand marks and logos are the shared brand kit's files: their metadata is the house set (title, author, description, copyright, comment) with no tool name, and every repository of every group carries the same bytes. The decoded images are unchanged. The ANULUM logo, the Fortis Studio logo and the ANULUM company logo are owner-supplied marks like the others: `REUSE.toml` places them under `LicenseRef-Owner-Supplied-Emblem` instead of the repository licence, and that licence text names them. Every pinned size and digest follows.
- The source release v0.1.0 is archived on Zenodo. The README shows its DOI (10.5281/zenodo.24991284, all versions), `CITATION.cff` carries the version, the release date and both DOIs, and `COMPLIANCE.md` marks Semantic Versioning as implemented. The documentation policy accepts this one DOI and still refuses every other.
- The open Dependabot updates are adopted: the development lock moves coverage to 7.18.0, cyclonedx-bom to 9.0.2, markdown to 3.11.4, types-pyyaml to 6.0.12.20261122 and uv to 0.13.12; the workflows pin astral-sh/setup-uv at v10.4.2; CI installs uv 0.13.12, the locked version. The dependency and workflow receipts record what moved, and every pinned digest follows the changed files.
- `codemeta.json` describes the repository in the CodeMeta vocabulary: name, version, DOI, licence, author, repository and keywords, read from `CITATION.cff`, `.zenodo.json` and `repository-domain.json`. A test fails when the files disagree, and the repository policy requires the file and its licence sidecar.
- The documentation is published on GitHub Pages. The read-only documentation job uploads the site it built, and a new `pages` job of `ci.yml`, run after the `required` gate and only for a push to `main`, deploys it with the pinned `actions/deploy-pages`; it is the only job that holds `pages: write` and `id-token: write`. The workflow policy admits exactly that job and that upload, and refuses any other permission, environment, condition, dependency, runner, action pin or input; `workflow-provenance.json` records both actions.
- The open Dependabot updates are adopted: the development lock moves types-pyyaml to 6.0.12.20261206 and uv to 0.13.13; CI installs uv 0.13.13, the locked version. The dependency and workflow receipts record what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves cachecontrol to 0.15.0, certifi to 2026.11.20, charset-normalizer to 3.5.3, click to 8.5.1, cyclonedx-python-lib to 11.14.0, distlib to 0.4.5, filelock to 4.7.0, griffelib to 2.5.0, idna to 3.22, jsonpointer to 3.12, librt to 0.17.0, lxml to 6.2.1, markdown-it-py to 4.4.0, mkdocstrings-python to 2.0.12, mypy to 2.5.0, packaging to 26.4, pip to 26.3.1, platformdirs to 4.16.0, py-serializable to 2.2.0, pygments to 2.21.1, pymdown-extensions to 14.0.1, pyparsing to 3.3.4, python-discovery to 1.9.15, pyyaml to 6.0.5, ruff to 0.17.8, stevedore to 5.10.0, tomlkit to 0.15.3, types-jsonschema to 4.26.0.20261220, types-markdown to 3.11.4.20261217, types-pyyaml to 6.0.12.20261220, urllib3 to 2.8.1, uv to 0.14.0, virtualenv to 21.19.0, watchdog to 7.1.1 and zizmor to 1.33.1 and adds ast-serialize 0.13.1; the workflows pin actions/upload-pages-artifact at v5.0.1 and github/codeql-action at v4.39.7; CI installs uv 0.14.0, the locked version. The dependency and workflow receipts record what moved, and every pinned digest follows the changed files.
- The CodeQL analyses use the command-line tool 2.27.7 instead of 2.27.4, which fixes GHSA-xxjw-29hm-5vc9. They download the Python bundle instead of the complete one.
- The development interpreter moves from Python 3.15.2 to 3.15.3, the newest release of the 3.15 line.
- The tests give their child processes 120 seconds, so a busy machine no longer fails them.
- The dependency check refuses a release file for another platform than the receipt records. The lock keeps the hashes of every platform.
- The README, PRACTICES.md and COMPLIANCE.md state that the author reviews every change; they no longer promise an independent reader.
- The not-found page of the documentation site finds its style, logo and links, the site map lists the pages, and no font is loaded from Google.
- The dependency chain is up to date: the development lock moves jsonpointer to 3.13, types-jsonschema to 4.26.0.20261223, types-markdown to 3.11.4.20261223 and types-pyyaml to 6.0.12.20261223. The dependency receipt records what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves python-discovery to 1.9.16. The dependency receipt records what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves chardet to 7.8.0. The dependency receipt records what moved, and every pinned digest follows the changed files.
- The source check accepts a notice whose end year is any year from 2026 to the current one, in UTC.
- `repository-domain.json` and its schema no longer have the field `validation_profile`. It named a document that is not published, so no reader could check it. A descriptor that still carries the field is refused.
- The dependency chain is up to date: the development lock moves markdown to 3.11.5, rpds-py to 2026.12.2, types-jsonschema to 4.26.0.20261224 and types-pyyaml to 6.0.12.20261226. The dependency receipt records what moved, and every pinned digest follows the changed files.
- A check whose tool is stopped at its time limit closes the pipes of that tool.
- Downloads of the native tools and of the CodeQL bundle are repeated when a server does not answer or is unavailable for a moment.
- The licence badge of the README leads to the SPDX page of the licence.
- The check of the dependency receipt refuses a digest that ends with a line feed. Its patterns allow none, but the check read the end of a pattern as the end of the last line.
- The dependency chain is up to date: the development lock moves coverage to 7.18.1 and webcolors to 26.12.1. The dependency receipt records what moved, and every pinned digest follows the changed files.
- The dependency chain is up to date: the development lock moves pymdown-extensions to 14.1. The dependency receipt records what moved, and every pinned digest follows the changed files.
- `REUSE.toml` says why a path has another licence than the repository, and cites the recorded decision of the rights holder for the marks, the emblem and the logos.
- Downloads of the native tools and of the CodeQL bundle are repeated after a refused connection too.
- The dependency chain is up to date: the development lock moves python-debian to 1.2.0, types-jsonschema to 4.26.0.20261230, types-markdown to 3.11.5.20261229, types-pyyaml to 6.0.12.20261230 and zizmor to 1.34.0. The dependency receipt records what moved, and every pinned digest follows the changed files.
