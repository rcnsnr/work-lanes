# Board contract

## Display

Each lane has a short status, exactly one latest **verified** result, one concrete next action with its owner, and a human request only when needed. The detail is one short line: coordinator state, executor state, and a direct link to the latest evidence or continuation. Replace the previous summary on a meaningful verified change; retain history in the source. Never treat an instruction or a Goal as proof that execution began. Show coordinator and executor separately.

## Evidence and states

For each source retain, outside the visible row, a stable source identifier, event identifier, source sequence or comparable authoritative revision, observation time, evidence reference, and last confirmed cursor. Source time alone is not proof of ordering. If events cannot be ordered reliably, keep the last verified result and mark the new event unverified until checked at the source. Duplicate event identifiers have no effect. A late or older revision cannot overwrite a newer verified result. Missing access is `offline / unverified`, not success or failure. Preserve `parked` until an authorized owner explicitly resumes it; read-only observation does not resume it.

Distinguish `sent` from `started`, `committed locally` from `pushed`, and `tests passed` from `accepted by user`. Do not infer any later state. A stale observation is labeled `stale` with its last verification time; do not turn it into a new result. If nothing meaningful changed, do not rewrite the row.

## Safe update protocol

1. One writer owns a given board copy; a separate checker reviews evidence and proposed changes. If the same person must fill both roles, note that independent checking is unavailable; do not claim it occurred.
2. Read the board and source, compare source revision and event identifier with the last confirmed values, and prepare only meaningful changes. Never invent evidence.
3. If another update conflicts, stop, reread both board and source, recompute, and retry only if still current. If ordering or ownership remains unclear, leave the row unchanged and ask the owner.
4. Write the row, read it back, and verify the value and evidence link. Advance the cursor only after this readback succeeds. On failed or uncertain readback, do not advance it; reconcile on the next pass.

These are instructions for people and assistants, not an automatically enforced transaction or locking system. Read-only monitoring never starts work, grants approval, commits, or pushes. Instructions to another session require any platform approvals in force. Store only information appropriate to the board's access level.

## Session handoff

Lane and role identity stay stable; a source session link can change. Follow only a direct, explicit handoff in the selected old source that the user approved, identifying the successor's full session ID/link and the same project and role. Verify access, identity and that relationship, then read the successor before switching. Do not search unrelated sessions, broaden access, create a second executor or duplicate monitoring. Retain the old link as historical evidence outside the current lane.

If the successor is inaccessible, ambiguous or belongs to another project or role, mark the handoff pending / unverified; preserve the last verified evidence with its source and time, and never present the old source as current. Recheck only within authorized scope; ask once for a clear user decision when necessary. Events from a previous source cannot overwrite the successor's verified result, even when delayed; deduplicate by source and event ID and do not compare unrelated source revisions as if globally ordered.

Update the active pointer and existing schedule's selected source consistently within the authorized scope. Read back the board write and schedule configuration; only after both verify may the cursor/index advance and the handoff be reported complete. These surfaces are not an atomic transaction: if either update or readback fails, mark the handoff pending, keep the cursor unchanged, reconcile by rereading both, and never claim monitoring is current. On conflict, reread the board, source and schedule before retrying. Monitoring remains read-only toward sessions: no work, instruction, approval, commit or push.
