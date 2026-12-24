# Advanced and fallback monitoring

The [bootstrap prompt](setup-prompt.md) already covers board creation, a live read-only rehearsal, and a scheduled check. This page is optional when you need to revisit an existing setup; it is not a second required prompt.

Tell your Dot which already selected board and sessions to reuse, what frequency you want, and whether to inspect, change, or stop the schedule. The bootstrap authorization and board contract still apply: no account-wide search, duplicate automation, unrelated access, or work in observed sessions. A schedule may be created or updated with your authorization only after a successful permitted live read-only rehearsal and must be read back. If no frequency was selected, request five minutes; if unsupported, report the actual supported frequency. Honor mandatory platform approvals.

If a connector or scheduler is unavailable, use a redacted excerpt or direct evidence reference and maintain the board manually. Preserve the last verified result during offline periods. Say which step failed; never represent a manual fallback as an enabled schedule. To stop, ask your Dot to disable the matching automation and verify the result, or disable it yourself in your account if the tool is unavailable.

## Existing users: copy for a handoff

Use this when a selected coordinator or executor has an explicitly user-approved successor. Fill only missing references; do not put private links in this public repository.

```text
Update my existing Work Lanes board and existing schedule for the selected project: [project], role: [role], old source: [full link], approved successor: [full link]. Read the selected old source and verify the direct user-approved handoff, full successor identity, same project and role, and authorized access; then read the successor. Preserve the lane and role identity and old link as historical evidence. Update the active pointer in that lane and the existing schedule to the successor, without changing the rest of the scope or creating another executor or schedule. Read back both updates before advancing the cursor/index or claiming completion. On conflict reread both surfaces and sources; on failed readback keep the cursor unchanged and reconcile. Ignore duplicate and late old-source events. If access or identity fails, show pending / unverified, retain the last verified evidence with its source and time without calling it current, recheck only in scope, and ask me once if a decision is needed. Respect platform approvals. Monitoring must not start work, instruct sessions, approve, commit or push. Report the verified active source and schedule or the exact pending step.
```
