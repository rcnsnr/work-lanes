# Work Lanes

A small, evidence-first board for coordinating your own Codex sessions with your own Dot. Built by rcnsnr. This is an independent open-source method, not an official OpenAI product.

## Start here

1. Use this template to create a **private** repository in your own account, or copy these files into your own private workspace. Review who can access it before adding real information.
2. Copy [the empty board](docs/board.md) into a Space/Page you control, or use it as a local document. It is a copyable Markdown template; no Space is created for you.
3. Read [the setup prompt](docs/setup-prompt.md), select your own coordinator and executor session links, and paste the prompt into your Dot. Supply only links you intend to share. If a connector cannot read a session, use the manual evidence route in the prompt.
4. Ask for a **read-only check of only those first two sessions**. Review the evidence and confirm the first lane before copying it to your board. The check starts no work.
5. After a successful rehearsal, you may choose to enable your own connections or scheduled read-only checks in your account. This repository installs none of them.

[Turkish quick start](docs/hizli-baslangic.md) · [Board contract](docs/contract.md) · [Role snippets](docs/roles.md) · [Fictional demo](examples/demo.md) · [Rehearsal](examples/rehearsal.md)

## Verify locally

Run `python3 tests/verify.py` from the repository root. It checks local links, the examples, Markdown hygiene and common sensitive-data patterns with Python's standard library. These checks cannot prove that a connector works, identify every secret, or establish user acceptance. No live service or account is contacted.
