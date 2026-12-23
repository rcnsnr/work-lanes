# Synthetic first-path rehearsal

This is a worked example, not a real installation or third-party trial. Imagine a person copies the empty board and supplies two fictional session references to the setup prompt. Both references are represented only by the local [fictional evidence](evidence.md). The coordinator is monitoring; the executor is parked. The checker reads that evidence and the person confirms the proposed [demo row](demo.md). The row is then copied to the imagined board and read back. No external service is contacted.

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
