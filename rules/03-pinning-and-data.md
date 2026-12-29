# Pinning and data

## Pinning

Anything pinned by a git tag isn't pinned at all: a tag, like a branch, can
be moved after you read it. Pin anything fetched from git by its full
commit SHA, with the readable version beside it:
- **GitHub Actions and reusable workflows:** `uses: owner/repo@<full SHA> #
  v1.2.3`. Never `@main`, and not a tag such as `@v1` unless one of the
  exceptions below applies. Dependabot's `github-actions` ecosystem keeps
  SHA pins and their version comments current.
- **`pre-commit` hooks:** `rev: <full SHA>  # frozen: v6.0.0`, as
  `pre-commit autoupdate --freeze` writes it, rather than a tag.
- **Git dependencies in Poetry, Cargo, and the like:** `rev = "<full SHA>"`
  rather than `tag =`, and never `branch =`.
- **Anything else that takes a git ref:** a commit SHA.

**Plugin marketplaces are exempt.** A Claude Code or Codex marketplace, and
the plugins it lists, may follow their default branch, as dotfiles installs
regulad/skills and the others. Pinning one is still allowed where a project
wants it, as homelab pins `alock` in its `.claude/settings.json`.

A tag is fine in two cases. Say which one applies, in a comment beside it:
- **The ecosystem makes the tag immutable,** so a published version can't be
  moved or replaced. Examples are a GitHub release marked immutable, or a
  depot that refuses to republish a version.
- **The reference deliberately follows a major version** rather than a
  precise one. For example:
  - a container image tag `:1` that auto-updates within its line;
  - in a traditional package manager, a SemVer requirement on a major
    version: Cargo's `serde = "1"`, npm's `"^1.4.0"`, Poetry's `^1.4`.

  There is no precise version to pin there, so the tag or range is the
  honest reference. A project that follows Semantic Versioning fully falls
  under this case: following its major version takes only compatible
  releases.

**Don't assume a project follows SemVer because its versions look like
SemVer.** Many don't, especially projects developed with LLMs. RenderCV is
the canonical example: SemVer-shaped versions without SemVer's guarantees.
- **Get positive confirmation before following a major version:** the
  project says it follows SemVer (in its README, CONTRIBUTING or changelog),
  and its release history agrees, with breaking changes only in major
  releases.
- **Without confirmation, pin a precise version.**
- **Record the finding beside the dependency,** as a comment in the
  manifest where its format allows one (`Cargo.toml`, `pyproject.toml`, YAML
  files). For example:
  - `# follows SemVer: its CHANGELOG says so and its history agrees (checked 2026-11-22)`;
  - `# not SemVer despite its version format: pinned exactly`.

  Where the format can't hold a comment, as with `package.json`, record it
  in the project's docs.

Packages resolved through a lockfile with checksums are already pinned by their
content: those from crates.io through `Cargo.lock`, those from PyPI through
`poetry.lock` or `uv.lock`, and Go modules through `go.sum`. Their version
numbers are fine as they are.

## Data files and constants

- **Prefer JSON5 to JSON for data you define,** wherever the consumer reads
  it, for example `renovate.json5`, or a file the project's own code loads
  with a JSON5 parser. The main reason is comments. Where a tool reads JSONC
  instead, as VS Code's settings and `tsconfig.json` are, use that.
- **Keep strict JSON only where the consumer requires it,** as `package.json`
  and Claude Code's `settings.json` do. Put the notes a comment would carry
  in the project's docs.
- **Record the provenance of every magic number or secret** you generate or
  bring in, as a comment beside it: the tool, its version, and the exact
  call, or the source it came from. For example:
  `# generated with Python 3.15.0's stdlib secrets.token_urlsafe(16)`, or
  `# from RFC 9000, section 17.2`. A secret's comment sits beside its key in
  the SOPS file. The comment never contains the value itself. A credential a
  service issues (a GitHub token, a provider's API key) gets no comment:
  there's nothing of ours to record.

## Citing outside sources

- **A statement taken from an outside source, and written as fact, carries a
  link to that source and the date it was fetched,** wherever it's written: a
  reply, a document, a task's notes, a skill, a history note. An outside source
  is anything beyond the work at hand, such as a web page, another project's
  file, a vendor's policy or a chat message.
- **Link to the place that says it:** the file rather than the repository, a
  message link for a chat message, and the page itself where a community keeps
  its rules somewhere else.
- **Write the date as `checked December 28, 2026`.** It's the day the source
  was fetched. A fact carried over from earlier work keeps that day: don't
  restamp it without reading the source again.
- **Say so where the source wasn't read directly,** as with a search engine's
  summary of a page that refuses automated fetches.

## Secrets in a session's output

- **Never print a secret.** Read or decrypt one only where nothing echoes
  it: not a command's output, an error message, a log, a diff, or a test's
  failure report. To check something about a secret, print only what a
  parser picks out of it (a URL's host, a key ID's first and last four
  characters), or compare keyed hashes instead of values.
- **Don't hide a secret with `sed`, `grep` or `awk`.** A multi-line value,
  such as a PEM key, slips past a line pattern, and `grep`'s context flags
  (`-A`, `-B`, `-C`) print a secret's neighbors. Keep the value out of the
  output in the first place.
- **A secret that reaches a session's output is exposed,** since the
  transcript keeps it. Tell the operator at once, and rotate it before any other
  work goes on, with their approval for each change the rotation takes.
- **Short-lived credentials are the exception.** A token produced on demand,
  a session token or a challenge response that can't outlive 24 hours may be
  disregarded: say in one line that it printed, and rotate nothing.
