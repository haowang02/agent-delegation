# Codex (`codex`)

## Start

```bash
codex exec --json -o "$run_dir/final.md" -s read-only - \
  < "$brief" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

The final `-` reads the prompt from stdin. Use `-C` to set the working directory or
`--skip-git-repo-check` to run outside a Git repository. Select a model with `-m` if needed.

- For authorized edits, change `-s read-only` to `-s workspace-write`. Use `--worktree` to
  start in a separate Git worktree. Record its path for follow-up.
- `-s` governs shell commands. Check network policy and connected tools separately.
  Avoid `--trust` for a one-off run because it saves project trust for future sessions.

## Read the result

Save `thread_id` from the `thread.started` event. Look for `turn.completed` and read
`final.md` for the last assistant message. On `turn.failed`, `error`, or missing output,
check the event stream and stderr.

## Resume

```bash
codex exec --json -o "$run_dir/final.md" -s read-only resume "$session_id" - \
  < "$delta" > "$run_dir/events.jsonl" 2> "$run_dir/stderr.log"
```

Keep `-s` before `resume`. Use the saved thread ID instead of `--last` when multiple
sessions share a directory. Omit `--ephemeral` if you need to resume.
