# Antigravity (`agy`)

## Start

```bash
agy --output-format json --log-file "$run_dir/agy.log" \
  --print="$(cat "$brief")" > "$run_dir/result.json" 2> "$run_dir/stderr.log"
```

Use the default CLI project for one-off work. Pass `--project` to select an existing project,
`--new-project` to create one, or `--add-dir` to add another workspace. Check sign-in with
`agy login --status` if needed.

- `--print=value` handles prompts starting with a hyphen but exposes the brief in process
  arguments. For long or sensitive inputs, reference an accessible file or use
  [streaming JSON on stdin](https://antigravity.google/docs/cli/headless/#stream-prompts-from-stdin).
- Print mode can default to `auto` and edit workspace files. Set `--mode` to match the task.
  `--sandbox` restricts terminal commands. Check file tools separately.
- Use `--print-timeout 15m` to cap a turn at 15 minutes. The default has no time limit.

## Read the result

Save `conversation_id` from `result.json`. Check the exit code and `status == "SUCCESS"`
before using `response`. Read `error` on failure, or check `agy.log` if the JSON is incomplete.

Check stderr for permission denials even on success. Print mode can skip an action and
still return a reply. Avoid `--dangerously-skip-permissions`, which approves all tool requests.

## Resume

```bash
agy --conversation "$session_id" --output-format json --log-file "$run_dir/agy.log" \
  --print="$(cat "$delta")" > "$run_dir/result.json" 2> "$run_dir/stderr.log"
```

`--conversation` restores the associated project. `--continue` picks the latest conversation.
