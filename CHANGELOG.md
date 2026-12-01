# Changelog

All notable changes to this project are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- A guide with one full review of a Celery pull request: the verdict, the findings we checked by reading the code, the one we think is wrong, and what the run does not show.

### Changed

- `chg-breaking-change-taxonomy` now asks to record each breaking change in the commit, change description, or release note, and says what a consumer check is.
- A change makes a problem worse when it makes it happen more often or reach more inputs. The skill and `llms.txt` say so.
- In a pull request review, only problems the change introduces or makes worse count toward the verdict. Older ones are tagged `pre-existing` and do not block. Any other review still counts every `FAIL`.
- `llms.txt` now states the verdict rule, the default depth, and the `N/A` line, and says to download files or install the skill because some fetch tools summarise them. `llms-full.txt` carries the same text.
- The adoption line covers reviewing someone else's change too, and says to download the files with `curl`.
- The footer and the home page link `llms-full.txt`.

### Fixed

- `llms.txt` now says that a diff review also covers the function, module, service, system, and codebase cards its changed lines touch. The skill already said this.

## [0.2.0] - 2026-11-29

The first release under [Semantic Versioning](docs/versioning.md). Every change in detail: [docs/changelog/0.2.0.md](docs/changelog/0.2.0.md).

### Added

- Frozen releases at `/v/<version>/` with `cards.json`, its schema, and a badge. One version number covers the cards, the site, and the skill.
- 309 stable cards, up from 114 in 0.1.0.
- Guides, including a secure code review checklist and one on reviewing with AI agents. An FAQ and an audit procedure.
- A share image for each page, and a ping to IndexNow search engines after each deploy.

### Changed (breaking)

- `schema_version` of `cards.json` went from 4 to 5, and the skill's file layout changed. Large levels are split into parts.

### Fixed

- The secret-scan card and empirical mode no longer let an agent send values to a live service.
- The eval comparison says that the whole-codebase gain comes from how that task is graded.
