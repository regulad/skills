# Statistics

The operator's portfolio, by-the-hour billing and knowledge of how their
projects are used are built from the statistics below. Keep each one accurate
wherever you work.

## Language statistics

GitHub's language statistics, which Linguist computes from each
repository's default branch, feed the operator's portfolio. Where Linguist's own
detection gets a repository wrong, correct it in the repository's
`.gitattributes`.

- **Generated code is `linguist-generated`,** which also collapses it in
  diffs.
- **Vendored code is `linguist-vendored`:** anything the project didn't
  write, such as a copied library, another project's sources or a
  decompiled jar.
- **A file in a different language than it appears to be is
  `linguist-language=<name>`,** with spaces in the name written as hyphens.
  A Jupytext script paired with a notebook holds the notebook's code, so
  `*.pct.py linguist-language=Jupyter-Notebook` counts it as the notebook,
  while `*.ipynb linguist-detectable=false` keeps the saved outputs, which
  Linguist would count as code, out.
- **Mark only what Linguist gets wrong.** It already leaves out common
  vendored and generated paths, such as `vendor/`, `third_party/` and
  `node_modules/`, and it never counts submodules. Give each rule a comment
  saying where the code comes from.

## WakaTime

WakaTime's records of time spent bill the operator's hours and categorize
their portfolio.

- **Every tool that supports WakaTime has it configured:** editors, IDEs
  and the agents themselves. A tool that lacks it is a dotfiles change, so
  propose it.
- **LLM usage is attributed accurately.** WakaTime's plugins for Claude Code
  and Codex record an agent's work as AI coding, apart from the operator's
  own. Keep them working, and tell the operator when one is missing or
  failing.
- **Time lands under the right project.** WakaTime names a project after
  its folder. Where that would file the time under the wrong project, a
  `.wakatime-project` file at the project's root names the right one on
  its first line.

## Sentry

Sentry counts transactions for embedded apps and other sites whose use
Google Analytics fits poorly. Its projects and DSNs are homelab's, from
`tofu/sentry`: ask for them in the homelab hand-off.

## Google Analytics

Google Analytics tracks UTM parameters, the activity on the sites the operator
manages, and any action that doesn't fit the metric-driven counts Sentry
keeps. Its properties and measurement IDs are homelab's, from `tofu/ga4`: ask
for them in the homelab hand-off.

## Privacy policies

A project that sends anything to Sentry or Google Analytics discloses it
in its privacy policy: which service, what it collects and why. Update the
policy in the same change that adds or widens the collection. Where a
project has no privacy policy, raise it with the operator before adding the
collection.
