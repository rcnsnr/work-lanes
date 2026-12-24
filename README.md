# Work Lanes

See the latest verified result and next action for your Codex work at a glance, using your own Dot and a simple board.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![GitHub template](https://img.shields.io/badge/GitHub-template-2f6f9f.svg)](https://github.com/rcnsnr/work-lanes/generate)

[Quick start](#start-here) · [Türkçe başlangıç](docs/hizli-baslangic.md) · [Apply with your Dot / Dots ile uygulama](docs/apply-with-dot.md)

## A lane at a glance

![Fictional Work Lanes board showing six project rows, statuses, session links, evidence, next actions and decisions](assets/work-lanes-preview.png)

*Illustrative preview — fictional data*

[Download the interactive demo (fictional)](examples/board-preview.html) using GitHub’s “Download raw file” control, then open the HTML file in a browser. Its session links open example panels within the file.

Fictional example:

| Lane | Status | Latest verified result | Next action · owner | Human needed |
| --- | --- | --- | --- | --- |
| Sample guide | Parked | Draft reviewed | Decide whether to resume · Casey | Resume decision |

Coordinator: monitoring · Executor: parked · [Fictional evidence](examples/evidence.md)

## Who it is for

For people who want a concise, evidence-based view of their own Codex sessions and choose how to coordinate them through their Dot. Work Lanes is not a Codex UI. The repository does not install a Dot or run setup by itself; your authorized Dot can create a private board and schedule using supported tools. It is an independent open-source method, not an official OpenAI product. Built by rcnsnr.

## Start here

1. Copy the single [bootstrap prompt](docs/setup-prompt.md) into your Dot. Provide only the project and coordinator/executor session links you choose, either with the prompt or when asked.
2. With your authorization and supported tools, Dot creates or reuses your private board, checks only those sessions, verifies its first lane, and, after a successful live rehearsal, creates or reuses scheduled read-only monitoring. The default is five minutes when supported.
3. Review the reported board, evidence, schedule and stop method. If access or tooling is missing, follow the manual fallback. A private copy of the repository is optional; the public files are reference material, not a place for your data.

[Session handoff for existing users](docs/scheduled-monitoring.md#existing-users-copy-for-a-handoff) · [Board contract](docs/contract.md) · [Role snippets](docs/roles.md) · [Fictional demo](examples/demo.md) · [Rehearsal](examples/rehearsal.md)

## Verify locally

Run `python3 tests/verify.py` from the repository root. It checks local links, the examples, Markdown hygiene and common sensitive-data patterns with Python's standard library. These checks cannot prove that a connector works, identify every secret, or establish user acceptance. No live service or account is contacted.

## Feedback and contributions

Open an issue with a concrete problem or suggest a focused improvement in a pull request. Do not include private session links, personal data, or credentials.

## Support

[Sponsor rcnsnr](https://github.com/sponsors/rcnsnr) if you wish. Sponsorship is optional. If you reuse this template, remove or replace `.github/FUNDING.yml` for your own project.
