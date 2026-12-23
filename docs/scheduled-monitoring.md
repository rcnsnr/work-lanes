# Optional scheduled read-only monitoring

Use this only after you have confirmed the first lane. First run a live read-only check with permitted access to the selected sessions and the board; continue only when you have verified that it succeeds. If access or a required approval is missing, use the manual evidence route in the [setup prompt](setup-prompt.md). You choose and enable any connection or schedule yourself, using your account's available controls. This text does not create a permission, connection, automation, or schedule.

Copy and fill in the prompt:

```text
Help me prepare a scheduled read-only Work Lanes check after my first lane has been confirmed. Selected coordinator session: [link]. Selected executor session: [link]. My board: [link]. Desired frequency: [frequency and time zone].

First, check only these selected sessions and board using access I have already permitted. Run one live read-only rehearsal and show me the evidence and result. If access or required platform approval is missing, stop and ask me for a redacted excerpt or direct evidence reference; do not create access or infer success. Only after I verify the first live rehearsal, explain the available steps for me to enable a schedule in my own account. Do not create or enable a schedule, automation, connection, or permission yourself.

For each later check, follow the Work Lanes board contract and use one writer and a separate checker. Observe only; do not start or instruct tasks, grant approvals, commit, or push. Keep coordinator and executor states separate, preserve parked status, and distinguish sent from started, local commit from push, and tests from my acceptance.

If a source is offline, remain silent and preserve the last verified evidence and result; mark its state offline / unverified on the board when that is possible without inventing evidence. Change the short lane only for a meaningful verified change. Ignore duplicates and do not let stale or unordered events replace a newer verified result. On conflict, reread the board and source and reconcile. After an update, read it back and verify it before advancing the cursor; if verification fails, do not advance it. Keep history in the evidence source.

Notify me only when a real decision or blocker needs my attention; routine checks and offline periods are silent. When I stop the monitoring, stop checking and do not restart it without my instruction. If the platform cannot support these conditions, tell me and leave the check manual.
```

The read-only check can propose a board update; an actual board write requires the user's authorization and the platform's applicable approvals. A schedule observes work and never authorizes work in another session.
