# Agent Delegation

Delegate a task to a separate CLI agent, collect its reply or files, and resume the session
later. You can ask for a verbatim reply, a second opinion, or changes to your workspace.

## Usage

```text
> Ask Codex to review this diff and return its reply verbatim.
> Get a second opinion from Claude Code on the migration plan.
> Ask agy and Pi to review the proposal independently, then compare their findings.
> Resume the OpenCode session and apply the fix we chose.
```

Name a CLI or let the skill choose one that fits the task. For follow-ups, include the
session ID if you have it.

## Supported CLIs

Start with [SKILL.md](skills/agent-delegation/SKILL.md). Each guide shows how to start a run,
read its output, and resume by ID. The versions below were checked on 2026-12-15.

| CLI guide | Version | Session ID |
| --- | --- | --- |
| [Codex](skills/agent-delegation/references/codex.md) | 0.177.4 | `thread_id` |
| [Claude Code](skills/agent-delegation/references/claude.md) | 2.1.347 | `session_id` |
| [OpenCode](skills/agent-delegation/references/opencode.md) | 2.5.1 | `sessionID` |
| [Pi](skills/agent-delegation/references/pi.md) | 1.10.0 | `id` in the session header |
| [Antigravity](skills/agent-delegation/references/agy.md) | 1.5.31 | `conversation_id` |

## Install

The skill is Markdown. You need a shell and at least one CLI configured for its provider.
The examples use Bash syntax.

### With `npx skills`

```bash
npx skills add haowang02/agent-delegation
```

To install globally for all five agents without prompts, run this command.

```bash
npx skills add haowang02/agent-delegation -g -y \
  -a claude-code -a codex -a opencode -a antigravity-cli -a pi
```

### Claude Code plugin

```text
/plugin marketplace add haowang02/agent-delegation
/plugin install agent-delegation@agent-delegation
```

### Codex skill installer

```text
$skill-installer install https://github.com/haowang02/agent-delegation/tree/main/skills/agent-delegation
```

### Manual installation

Clone the repository and link the skill into the directories your agents use, skipping existing installs.

```bash
git clone https://github.com/haowang02/agent-delegation.git ~/.local/share/agent-delegation
for d in ~/.agents/skills ~/.claude/skills ~/.config/opencode/skills ~/.gemini/config/skills; do
  mkdir -p "$d"
  if [[ ! -e "$d/agent-delegation" && ! -L "$d/agent-delegation" ]]; then
    ln -s ~/.local/share/agent-delegation/skills/agent-delegation "$d/agent-delegation"
  fi
done
```

## Validation

Run `python3 -m unittest discover -s tests -v` to check packaging, links, Bash syntax, and
the example flags against each installed CLI's help. These checks skip missing CLIs and
do not send prompts or test provider access.

## License

[MIT](LICENSE)
