# Work Lanes

See the latest verified result and next action for your Codex work at a glance, using your own Dot and a simple board.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![GitHub template](https://img.shields.io/badge/GitHub-template-2f6f9f.svg)](https://github.com/rcnsnr/work-lanes/generate)

[Quick start](#start-here) · [Türkçe başlangıç](docs/hizli-baslangic.md) · [Apply with your Dot / Dots ile uygulama](docs/apply-with-dot.md)

## A lane at a glance

Fictional example:

| Lane | Status | Latest verified result | Next action · owner | Human needed |
| --- | --- | --- | --- | --- |
| Sample guide | Parked | Draft reviewed | Decide whether to resume · Casey | Resume decision |

Coordinator: monitoring · Executor: parked · [Fictional evidence](examples/evidence.md)

## Who it is for

For people who want a concise, evidence-based view of their own Codex sessions and choose how to coordinate them through their Dot. Work Lanes is not a Codex UI and does not automatically install a Dot, create a Space, grant access, or start a schedule. It is an independent open-source method, not an official OpenAI product. Built by rcnsnr.

## Start here

1. Use this template to create a **private** repository in your own account, or copy these files into your own private workspace. Review who can access it before adding real information.
2. Copy [the empty board](docs/board.md) into a Space/Page you control, or use it as a local document. If you have permitted Dot/Space access, ask your Dot to create your first empty private board in your own Space; otherwise copy it manually. The repository creates no Space.
3. Read [the setup prompt](docs/setup-prompt.md), select your own coordinator and executor session links, and paste the prompt into your Dot. Supply only links you intend to share. If a connector cannot read a session, use the manual evidence route in the prompt.
4. Ask for a **read-only check of only those first two sessions**. Review the evidence and confirm the first lane before copying it to your board. The check starts no work.
5. After confirming the first lane, use the optional [scheduled monitoring prompt](docs/scheduled-monitoring.md) for a live read-only check and, if successful, choose your own frequency and set it up in your account. This repository installs nothing.

[Board contract](docs/contract.md) · [Role snippets](docs/roles.md) · [Fictional demo](examples/demo.md) · [Rehearsal](examples/rehearsal.md)

## Verify locally

Run `python3 tests/verify.py` from the repository root. It checks local links, the examples, Markdown hygiene and common sensitive-data patterns with Python's standard library. These checks cannot prove that a connector works, identify every secret, or establish user acceptance. No live service or account is contacted.

## Feedback and contributions

Open an issue with a concrete problem or suggest a focused improvement in a pull request. Do not include private session links, personal data, or credentials.

## Support

[Sponsor rcnsnr](https://github.com/sponsors/rcnsnr) if you wish. Sponsorship is optional. If you reuse this template, remove or replace `.github/FUNDING.yml` for your own project.
