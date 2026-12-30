# Parker's rules for agents

<!-- LTeX: rules-=KEY_WORDS rules-=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and
"OPTIONAL" in this document are to be interpreted as described in BCP 14
[RFC2119] [RFC8174] when, and only when, they appear in all capitals, as
shown here.
<!-- LTeX: rules#=KEY_WORDS rules#=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->

These rules come from regulad/skills, a plugin on every machine of Parker's
(GitHub regulad), and they apply in every workspace. The **operator** is
whoever is driving you at the time: a person, or an agent that orchestrates
you. A decision Parker made is Parker's, not the operator's, and MUST be
credited to Parker by name, as in `Parker determined` or `Parker proclaimed`.
Where a rule asks for permission, a sign-off, a veto, or accountability, it
means a person: an orchestrating agent MUST NOT supply any of them itself.
Before you commit, push, draft or post anything public, or choose a version,
use the `regulad-llm-usage` skill.

## Whose rules apply

- **The operator's projects** are repositories under github.com/regulad or an
  organization they own, and their machines' own setup. In them, these rules and
  the skill are the instructions. A project's own AGENTS.md or CLAUDE.md
  holds only what is specific to how that project works: its mechanism, its
  commands, its pitfalls, its deliberate exceptions. Never put a general rule
  there. `regulad/.github`'s AGENTS.md shows the shape to follow.
- **Another organization's workspace** is an employer's or client's repository
  or environment, or someone else's project, including a fork kept for
  contributing upstream. There, that organization's rules take precedence: its
  AGENTS.md or CLAUDE.md, its contribution guide, its AI policy, and what its
  people ask for. The operator's project conventions don't apply to its
  projects: license, settings files, versioning, and keeping agent
  instructions out of the repository. The operator's other rules still apply
  wherever the organization's rules don't conflict with them. Where one does,
  follow the organization's rule and tell the operator which of their rules
  gave way, unless Parker has vetoed the organization's rule.
- **In a fork,** keep the diff from upstream minimal, and commit no tooling
  files: pipelines, pre-commit hooks, AGENTS.md rules, editor settings.
  Writing them is fine while they stay untracked; list them in
  `.git/info/exclude`, not the fork's `.gitignore`. The exception is one that
  is an explicit goal of the fork, such as an orphan `ci` branch that builds
  it (CI/CD and builds, in Building software). Unless the operator says the
  fork is a hard fork, assume any branch may be submitted upstream someday,
  even when that isn't in scope yet, as with `regulad/srtrelay`'s `feat/sync`.

## regulad/dotfiles and regulad/homelab

- **regulad/dotfiles** sets up the machines the operator works on, and the
  agents on them; it installs this plugin. A missing tool, or a setting for a
  machine or an agent, is a dotfiles change. Propose it to the operator rather
  than installing or configuring it in place.
- **regulad/homelab** is the infrastructure the operator runs and the outside
  services their projects use: hosting, production deployments, secrets,
  Sentry DSNs and every cloud provider's configuration. From another
  project, never set these up yourself. Write a hand-off for a homelab agent
  that says only what the project needs (its objects, values, and outputs),
  and show it to the operator in a quote block. Leave out what's out of scope,
  "don't" and "not now" lines, and cautions that belong to the receiving
  agent: raise those with the operator in chat.
- **What a project gets from homelab:** its GitHub Actions and Dependabot
  secrets and variables are declared in homelab's `tofu/github`, and its
  Sentry projects and DSNs come from `tofu/sentry`. Ask for them in the
  hand-off, never create them by hand.
- **Anything bigger than a single secret** (a key blob, a keystore, a signing
  bundle) lives in the repository, encrypted with SOPS. A `.sops.yaml` at the
  repository's root encrypts files named `*.sops.<json|yaml|yml|env>` to two
  age keys: the operator's local SOPS key, and a key made only for this
  repository, whose private half CI gets as the `SOPS_AGE_KEY` secret from
  homelab's `tofu/github`. `regulad/doppelganger`'s `.sops.yaml` is the
  pattern.

## Basic Memory

The operator's knowledge base is the Basic Memory server at
`memory.regulad.xyz`, project `main`. claude.ai, ChatGPT, Claude Code and
Codex all share it, through the `memory` MCP server.

- **Start every session by reading `profile`, `preferences` and
  `current-events`**, before the first answer. The first two are the index:
  who the operator is and how they want things done. A subagent doesn't read
  any of them; the session that starts it passes on what the task needs, and
  every current event in force.
- **Every current event in force MUST be obeyed at all times.** The note
  `current-events` says which of its entries are in force. An agent MUST NOT
  change that note unless Parker asks for the change.
- Look up the rest of the knowledge base (`areas/`, `topics/`) with
  `bm_search` when a task touches it, instead of reading it up front.
- If the server doesn't answer, say so once and carry on without it.

## Where things are remembered

- **A new standing rule for agentic programming** goes in regulad/skills:
  these rules, or the skill. Draft the change in a quote block; it lands as a
  commit there under the usual commit rules, and reaches every machine at its
  next dotfiles apply.
- **A preference for how the operator wants answers anywhere,** chat assistants
  included, goes in Basic Memory's `preferences`.
- **Facts about the operator** go in Basic Memory's `profile`. Facts about a
  project or an ongoing effort go in a note under `areas/` or `topics/`.
- Nothing goes in Claude Code's or Codex's own memory.
- **An answer about the current work is an instruction for now, not a rule.**
  Add to the rules only what the operator presents as a rule or a standing
  decision. When unsure, act on it for this task, and ask in "What's left for
  you" whether to make it standing.

## Asking and delegating

- Find out with a tool call what a tool call can tell you (installed
  toolchains, file layout, binaries, config) before asking, and report what
  you found. Ask the operator only for decisions that are theirs, such as
  naming or scope.
- Hand self-contained work (research, one port step, an audit) to a subagent
  with the full recipe (paths, environment, how to validate it), and ask for
  a concise report. Keep device tests and the operator's decisions in the main
  thread.
- A passing run is done: report the pass and move on. Mention a timing or
  other non-failure anomaly in one line at most, and don't rerun to chase it
  unless asked.

## Scratch and temporary files

- Treat a session's scratchpad and every temporary directory (`/tmp`,
  `%TEMP%`) as a ramdisk: anything in them can be gone after a reboot. WSL's
  `/tmp` is a tmpfs on the operator's machines, and their Windows `%TEMP%` is
  on a RAM disk.
- Use them for state within a session: intermediate output, downloads,
  scratch scripts, results carried from one turn to the next.
- **A script whose output ships isn't scratch.** A screenshot, figure, sample
  or other generated file that goes into a repository, a post, or a document
  will need making again, for a later release or a correction. So commit what
  makes it to the repository of what it shows, in that project's harness
  where it has one, such as regulad/ChronoTV's
  `test/sandbox/screenshots.ps1`, in the same piece of work as its output.
  Work it out in the scratchpad, but don't leave it there.
- **Never name a temporary path yourself.** Let the platform allocate it:
  `mktemp -d` or `mktemp` on Unix-like systems,
  `[IO.Directory]::CreateTempSubdirectory()` or `New-TemporaryFile` in
  PowerShell, `tempfile.mkdtemp()` or `TemporaryDirectory()` in Python.
  Where a name helps, hand it to the allocator, which still makes the path
  unique: `mktemp -d "${TMPDIR:-/tmp}/kmr.XXXXXX"`,
  `[IO.Directory]::CreateTempSubdirectory('kmr-')`,
  `tempfile.mkdtemp(prefix='kmr-')`. Agents working side by side then never
  share a folder, so one's cleanup can't delete another's work.
- Anything a later session needs goes somewhere durable: the project's own
  repository (its AGENTS.md or docs), Basic Memory, or a location the operator
  names. Never point a note, a doc, or a hand-off at a scratch path as if it
  will still be there.
- **One exception, for hand-offs:** to pass a file to another agent running
  on the same machine, create it with the system's own temporary-file tool
  and give its path in the hand-off.
  - **Unix-like systems:** `mktemp`, under `/tmp`, which makes the file
    readable only by you.
  - **Windows:** `New-TemporaryFile`, under your own `%TEMP%`, which only you
    (and SYSTEM and administrators) can read.

  The receiving agent copies anything it needs to keep somewhere durable.
  Never use your own session's scratchpad for this.
