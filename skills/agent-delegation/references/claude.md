# Claude Code (`claude`)

## Start

```bash
claude -p --permission-mode plan --permission-prompts none --tools Read,Glob,Grep \
  --output-format json < "$brief" > "$run_dir/result.json" 2> "$run_dir/stderr.log"
```

Use print mode (`-p`) only in a trusted directory because it skips the workspace trust dialog.
`--permission-prompts none` denies actions that would otherwise require a prompt.

- For authorized edits, use `--permission-mode acceptEdits` and add the needed tools,
  such as `Edit` and `Write`. `--allowedTools` preapproves matching actions.
- `--tools` limits built-in tools. For tighter limits, `--restricted` confines file tools
  to working directories and ignores user, project, and local settings. Add
  `--strict-mcp-config` to exclude unlisted MCP servers. Managed policy still applies.

## Read the result

Save `session_id` from `result.json`. Check `is_error`, `subtype`, and `permission_denials`
before using `result`. Check stdout even on failure. Startup errors may appear only on stderr.

For progress events, use `--output-format stream-json --verbose` and capture stdout as JSONL.
Read the final `result` event after the process exits.

## Resume

```bash
claude -p --resume "$session_id" --permission-mode plan --permission-prompts none \
  --tools Read,Glob,Grep --output-format json \
  < "$delta" > "$run_dir/result.json" 2> "$run_dir/stderr.log"
```

Put changed instructions in the follow-up prompt because Claude can reuse the original
system prompt on resume. `--continue` picks the latest conversation in the directory.
Sessions started with `--no-session-persistence` cannot be resumed.
