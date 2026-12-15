# Check and return the result

## Check completion

Check the exit code, the CLI's completion or error events, and the output named in the brief.
A run can exit successfully even when a tool request was denied. An interrupted run may have
left usable files or completed an external action.

## Match the user's request

- **Relay.** Attribute the reply to the agent. For a verbatim relay, keep any status notes
  separate from the original text.
- **Verify.** Check claims against sources or test the artifact as the user will use it.
  For workspace edits, compare the changes with the starting state to protect existing work.
- **Integrate.** Resolve conflicting results using the user's criteria and the available
  evidence. Apply only authorized changes. Let the user make any decisions they reserved.

Return the answer, artifact location, or status. Flag unresolved issues and include the CLI
and session ID when useful for follow-up.

## Recover an incomplete run

If the process is active, use its handle to monitor or steer it. Before retrying, check for
partial changes and external effects to avoid duplicating work.

Resume with a correction if the prior context is useful. Start fresh if the session is
unavailable or its context would mislead the agent. Keep the same permission boundaries.
