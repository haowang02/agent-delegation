---
name: agent-delegation
description: >-
  Delegate work to a separate CLI agent, collect its reply, or resume its session. Use when
  the user asks for external CLI delegation or a second opinion from Codex, Claude Code,
  OpenCode, Pi, or Antigravity (agy), including requests that leave the CLI choice open.
license: MIT
metadata:
  version: 0.0.2
---

# Agent Delegation

## Choose the CLI

Use the user's chosen CLI, provider, and model. If the choice is open, pick a configured CLI
that can do the work within the requested permissions. If the chosen CLI is blocked, explain
why and confirm any material change before switching.

Read the relevant guide before launching. Check local help if a flag varies by version.

| CLI guide | Start | Resume |
| --- | --- | --- |
| [Codex](references/codex.md) | `codex exec` | `resume` |
| [Claude Code](references/claude.md) | `claude -p` | `--resume` |
| [OpenCode](references/opencode.md) | `opencode run` | `--session` |
| [Pi](references/pi.md) | `pi --mode json` | `--session` |
| [Antigravity](references/agy.md) | `agy --print` | `--conversation` |

## Delegate and collect

The Bash examples use `brief` for the absolute path to the prompt file. Create a fresh
private output directory for each turn with `run_dir=$(mktemp -d)`.

1. **Prepare the [brief](references/writing-the-brief.md).** Include the goal, accessible inputs,
   constraints, and expected output. Share only material authorized for the selected provider.
2. **Set access.** Run in the target workspace. Adapt the example's tools and permissions to
   the task. If the CLI and host cannot enforce a required boundary, report the blocker.
   Keep concurrent edits on separate targets, or run them in sequence.
3. **Track the run.** Save the process handle, session ID, response, and diagnostics. For a
   launch-only request, return the status and handle. Otherwise, wait for completion.
4. **[Return the result](references/verify-and-deliver.md).** Relay, verify, or integrate it as
   requested. Report missing outputs and blocked actions.

## Resume a session

Wait for the previous turn to finish. Use the same CLI and workspace, restore the intended
access settings, and pass the exact `session_id`. Set `delta` to the path of the follow-up
prompt file. Use a latest-session shortcut only if you know which session it selects.
