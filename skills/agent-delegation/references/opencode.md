# OpenCode (`opencode`)

## Start

```bash
opencode run --format json --agent plan \
  < "$brief" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

Pass the brief on stdin. To pin a model, choose one from `opencode models` and add
`--model provider/model` or `--model 'provider/model#variant'`.

- The built-in `plan` agent can write plan files and run permitted shell commands.
  Use `--agent build` for authorized project edits.
- The server controls permissions and tools. OpenCode uses a shared background server
  by default. Use `--standalone` for a private server or `--server` to select an endpoint.
  A private server still has host access.
- Headless runs reject interactive permission requests by default. `--auto` broadly
  approves eligible requests. Use it only when the task permits that scope.

## Read the result

Save the nonempty `sessionID` from the JSONL events. Join `part.text` from `text` events
in order, grouping by `part.messageID` to separate progress from the final response.
Check `error` events and stderr for failures or rejected actions.

## Resume

```bash
opencode run --format json --agent plan --session "$session_id" \
  < "$delta" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

Keep the original server and workspace. Check the ID before resuming because `--session`
can create a new session for an unknown ID. `--continue` picks the latest session.
