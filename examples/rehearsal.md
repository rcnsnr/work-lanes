# Synthetic first-path rehearsal

This is a synthetic worked example, not a live installation or third-party trial. Imagine a user pastes the single bootstrap prompt and selects two fictional sessions represented by [fictional evidence](evidence.md). The imaginary Dot reuses or creates a private board, reads the sources, writes the [demo row](demo.md), and reads it back. After a successful imagined live rehearsal, it creates a fictional five-minute schedule and reads back its enabled state. No real account, service, board, or automation is contacted or created.

Apply the contract to these hypothetical observations:

| Observation | Expected result |
| --- | --- |
| Executor unavailable | Mark offline / unverified; retain last verified result. |
| Old revision arrives after revision 4 | Ignore as stale; do not replace revision 4. |
| Same event identifier arrives again | Ignore duplicate. |
| Instruction sent, no start evidence | Show sent; do not claim started. |
| Local commit recorded, no remote evidence | Show committed locally; do not claim pushed. |
| Tests passed, no user decision | Show tests passed; do not claim accepted. |
| Parked, then passive monitoring | Remain parked until authorized resume. |
| New revision 5 verified and read back | Replace the row's old result, then advance cursor. |
| Conflicting edit or failed readback | Reread/reconcile; do not advance cursor. |

The proposed lane has one result, one next action and owner, a human request, and a single detail line linking directly to evidence. No live connector, board, platform approval, or scheduled check is tested here.

## Fictional handoff cases

These are synthetic expectations, not a live Dot runtime test. A fictional coordinator source A directly records a user-approved handoff to source B for the same project and role.

| Observation | Expected result |
| --- | --- |
| Verified handoff | Read B; replace the active pointer in the same lane and schedule, read both back, then advance cursor. |
| Successor inaccessible | Mark pending / unverified; retain A as historical evidence, not current. |
| Wrong project or role | Reject successor; keep handoff pending. |
| Delayed old-source event | Do not overwrite B's verified result. |
| Duplicate event | No change or duplicate schedule. |
| Readback failure | Do not advance cursor; reread and reconcile board and schedule. |
