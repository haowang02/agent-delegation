"""Check skill packaging, reference links, shell syntax, and installed CLI help."""

import json
import re
import shlex
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "agent-delegation"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS = SKILL_DIR / "references"

# Binary -> required arguments in both examples, explicit session selector.
IMPLEMENTERS = {
    "codex": (["exec", "--json", "-o", "-s"], "resume"),
    "claude": (["-p", "--permission-mode", "--permission-prompts", "--tools", "--output-format"], "--resume"),
    "opencode": (["run", "--format", "--agent"], "--session"),
    "pi": (["--mode", "--no-approve", "--no-extensions", "--no-mcp", "--tools"], "--session"),
    "agy": (["--output-format", "--print"], "--conversation"),
}

HELP_ARGS = {
    "codex": ["exec", "--help"],
    "opencode": ["run", "--help"],
}


def examples(binary):
    text = (REFS / f"{binary}.md").read_text(encoding="utf-8")
    return re.findall(r"```bash\n(.*?)\n```", text, flags=re.DOTALL)


def command_args(snippet):
    # Join shell continuations and normalize --flag=value without executing the example.
    words = shlex.split(snippet.replace("\\\n", " "))
    return [word.partition("=")[0] if word.startswith("--") else word for word in words]


def read_frontmatter(text):
    if not text.startswith("---\n"):
        raise AssertionError("SKILL.md must start with YAML frontmatter")
    end = text.index("\n---\n", 4)
    block = text[4:end]
    fields = {}
    key = None
    for line in block.splitlines():
        if not line.strip():
            continue
        nested = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", line)
        top = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if top:
            key, value = top.group(1), top.group(2).strip()
            fields[key] = "" if value in (">-", "|", ">") else value
        elif nested and key is not None:
            fields[f"{key}.{nested.group(1)}"] = nested.group(2).strip()
        elif key is not None:
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields, text[end + 5 :]


class FrontmatterTest(unittest.TestCase):
    def setUp(self):
        self.frontmatter, self.body = read_frontmatter(SKILL_MD.read_text(encoding="utf-8"))

    def test_name_matches_directory_and_rules(self):
        name = self.frontmatter["name"]
        self.assertEqual(name, SKILL_DIR.name)
        self.assertRegex(name, r"^[a-z0-9-]+$")
        self.assertLessEqual(len(name), 64)

    def test_description_names_supported_clis_and_fits_cap(self):
        description = self.frontmatter["description"]
        self.assertLess(len(description), 1024, "some orchestrators hard-cap the description")
        for phrase in ("Codex", "Claude Code", "OpenCode", "Pi", "Antigravity"):
            self.assertIn(phrase, description)

    def test_declares_license_and_version(self):
        self.assertEqual(self.frontmatter.get("license"), "MIT")
        self.assertRegex(self.frontmatter.get("metadata.version", ""), r"^\d+\.\d+\.\d+$")


class ProgressiveDisclosureTest(unittest.TestCase):
    def setUp(self):
        self.body = read_frontmatter(SKILL_MD.read_text(encoding="utf-8"))[1]

    def test_skill_md_stays_an_overview(self):
        self.assertLess(len(self.body.splitlines()), 500)

    def test_routing_pairs_each_guide_with_its_cli_and_session_selector(self):
        for binary, (_, selector) in IMPLEMENTERS.items():
            with self.subTest(binary=binary):
                row = next(line for line in self.body.splitlines() if f"(references/{binary}.md)" in line)
                self.assertRegex(row, rf"`{binary}(?: |`)")
                self.assertIn(f"`{selector}`", row)

    def test_local_markdown_links_resolve(self):
        pages = [ROOT / "README.md", SKILL_MD, *sorted(REFS.glob("*.md"))]
        for page in pages:
            text = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\((?!https?:|#)([^)#]+)(?:#[^)]*)?\)", text):
                with self.subTest(page=page.name, target=target):
                    self.assertTrue((page.parent / target).is_file())

    def test_long_references_have_a_table_of_contents(self):
        for path in sorted(REFS.glob("*.md")):
            with self.subTest(reference=path.name):
                text = path.read_text(encoding="utf-8")
                if len(text.splitlines()) > 100:
                    self.assertIn("Contents", text, f"{path.name} needs a table of contents")

    def test_no_orphan_references(self):
        body = SKILL_MD.read_text(encoding="utf-8")
        for path in sorted(REFS.glob("*.md")):
            with self.subTest(reference=path.name):
                self.assertIn(f"references/{path.name}", body)


class PerAgentReferenceTest(unittest.TestCase):
    def test_start_and_resume_use_the_intended_inputs(self):
        for binary, (required, selector) in IMPLEMENTERS.items():
            with self.subTest(binary=binary):
                start, resume = examples(binary)[:2]
                for snippet, prompt in [(start, "$brief"), (resume, "$delta")]:
                    args = command_args(snippet)
                    self.assertEqual(args[0], binary)
                    self.assertIn(prompt, snippet)
                    for arg in required:
                        self.assertIn(arg, args)
                self.assertNotIn(selector, command_args(start))
                args = command_args(resume)
                self.assertIn(selector, args)
                self.assertEqual(args[args.index(selector) + 1], "$session_id")
                if binary == "codex":
                    self.assertLess(args.index("-s"), args.index("resume"))

    @unittest.skipUnless(shutil.which("bash"), "bash not installed")
    def test_dispatch_and_resume_examples_parse_as_shell(self):
        for binary in IMPLEMENTERS:
            with self.subTest(binary=binary):
                for snippet in examples(binary):
                    completed = subprocess.run(
                        ["bash", "-n"], input=snippet, capture_output=True, text=True, timeout=10
                    )
                    self.assertEqual(completed.returncode, 0, completed.stderr)


class ManifestTest(unittest.TestCase):
    def setUp(self):
        self.plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.market = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )

    def test_plugin_manifest_points_at_the_skill(self):
        self.assertEqual(self.plugin["name"], SKILL_NAME)
        self.assertTrue((ROOT / "skills" / self.plugin["name"] / "SKILL.md").exists())
        self.assertIn(SKILL_NAME, self.plugin["homepage"])

    def test_marketplace_and_frontmatter_agree_on_version(self):
        frontmatter = read_frontmatter(SKILL_MD.read_text(encoding="utf-8"))[0]
        self.assertEqual(self.market["plugins"][0]["name"], SKILL_NAME)
        self.assertEqual(self.market["plugins"][0]["version"], self.plugin["version"])
        self.assertEqual(self.market["metadata"]["version"], self.plugin["version"])
        self.assertEqual(frontmatter.get("metadata.version"), self.plugin["version"])

    def test_readme_install_matches_repo_name(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"npx skills add haowang02/{SKILL_NAME}", readme)


class FlagParityTest(unittest.TestCase):
    """Compare documented flags with the installed CLI's own help output."""

    def test_example_flags_exist(self):
        for binary in IMPLEMENTERS:
            with self.subTest(binary=binary):
                if shutil.which(binary) is None:
                    self.skipTest(f"{binary} not installed")
                # Some CLIs put usage text on stderr even when help succeeds.
                completed = subprocess.run(
                    [binary, *HELP_ARGS.get(binary, ["--help"])],
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
                help_text = completed.stdout + completed.stderr
                self.assertEqual(completed.returncode, 0, help_text)
                advertised = set(re.findall(r"(?<![\w-])--?[a-zA-Z][\w-]*", help_text))
                flags = {
                    arg for snippet in examples(binary) for arg in command_args(snippet)
                    if arg.startswith("-") and arg != "-"
                }
                self.assertFalse(flags - advertised, f"{binary} help lacks {flags - advertised}")


if __name__ == "__main__":
    unittest.main()
