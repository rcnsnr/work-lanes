# Advanced and fallback monitoring

The [bootstrap prompt](setup-prompt.md) already covers board creation, a live read-only rehearsal, and a scheduled check. This page is optional when you need to revisit an existing setup; it is not a second required prompt.

Tell your Dot which already selected board and sessions to reuse, what frequency you want, and whether to inspect, change, or stop the schedule. The bootstrap authorization and board contract still apply: no account-wide search, duplicate automation, unrelated access, or work in observed sessions. A schedule may be created or updated with your authorization only after a successful permitted live read-only rehearsal and must be read back. If no frequency was selected, request five minutes; if unsupported, report the actual supported frequency. Honor mandatory platform approvals.

If a connector or scheduler is unavailable, use a redacted excerpt or direct evidence reference and maintain the board manually. Preserve the last verified result during offline periods. Say which step failed; never represent a manual fallback as an enabled schedule. To stop, ask your Dot to disable the matching automation and verify the result, or disable it yourself in your account if the tool is unavailable.
