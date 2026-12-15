# Pi (`pi`)

## Start

```bash
pi --mode json --no-approve --no-extensions --no-mcp --tools read,grep,find,ls \
  < "$brief" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

- `--tools` alone keeps MCP tools available. This example disables built-in MCP support
  and extension discovery. If the provider depends on an extension, enable only what
  the task needs. Pi runs with host process access.
- `--no-approve` skips project files that require trust, so include relevant instructions
  in the brief.
- For authorized edits, add `edit,write` to the tool list.
- Use `--model provider/id` to select a model. If needed, check access with
  `pi auth check --model "$model"`.

## Read the result

Save `id` from the first `session` record. Wait for `agent_settled` because Pi may retry
after `agent_end`, then check `aborted`.

Read text blocks from `message.content` in the last assistant `message_end` event.
Ignore duplicate streaming updates. Treat a final `message.stopReason` of `error` or
`aborted` as a failure even with a zero exit code.

## Resume

```bash
pi --mode json --no-approve --no-extensions --no-mcp --tools read,grep,find,ls \
  --session "$session_id" < "$delta" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

Pass the full ID or exact session path to `--session`. `--session-id` can create a session
if that ID does not exist. `--continue` selects the latest session for the directory.
