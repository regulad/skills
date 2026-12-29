# Tracking work

How far a to-do list escalates depends on how long it has to live.

- **Two or three steps you'll finish in this session:** no list at all.
  Just do them.
- **Work for now, inside this session** (a set of things to research, or to
  get done before the session ends): the harness's own task tools
  (`TaskCreate`, `TaskList`, `TaskUpdate`), which an agent team shares.
  Nothing of it is written anywhere that outlives the session.
- **Everything else:** a GitHub issue on the repository it belongs to. Not a
  `TODO.md`, a checklist in AGENTS.md or a Basic Memory note: AGENTS.md and a
  project's history hold design, decisions and what was done, never open work.
  - A `TODO` or `FIXME` in code names its issue, as `TODO(#123): …`. The
    pre-commit starter's `todo-needs-issue` hook refuses one without it.
    Don't set up automation that opens issues from comments, such as
    `todo-to-issue-action`.
  - Before opening an issue or commenting on one, show the operator the
    proposed text in a quote block, with its AI disclosure, and wait for their
    go-ahead. Only then post it with `gh`, verbatim. The `regulad-llm-usage`
    skill covers the text and the disclosure: the footer, or the template's
    own fields where it has them.

## The publishing queue

When a project with potential mass merchantability has gone gold, propose
adding it to the publishing queue, the `Publishing` list in the operator's
Nextcloud Tasks, and add it only once they agree. Publishing work is tracked
there rather than in GitHub issues. Use the `publishing-queue` skill.

A **depot**, such as PyPI, crates.io, npm, or Docker Hub, has a far higher bar
than a place to post: the operator views publishing there as a full endorsement
of the project. Their own, such as their Homebrew tap or Scoop bucket, are
where to experiment. `winget-pkgs` and Flathub, which expect packaging from
people other than the author, are held more loosely. Read "Depots" in the
`publishing-queue` skill before you suggest one, in any task.

## A project's plans and history

- **AGENTS.md says what is true at `HEAD`, in the present tense:** how agents
  work in the project (its tools, commands, conventions, and layout), its
  scope, its design and the decisions behind it, and what it already has for
  a job: "`clock.rs` pairs the clocks; use it rather than reading either
  clock again," not "we're moving the pairing into `clock.rs`." No `PLAN.md`,
  `DECISIONS.md` or similar file beside it.
- **State goes where it's kept current, never into AGENTS.md or the README:**
  - Open work, plans, and transitions (`we're switching to X`,
    `until #12 lands`, a configuration someone should try) are GitHub
    issues.
  - A workaround for another project's bug isn't open work of this
    project's own, so it gets no `TODO` and no issue here: the code it works
    around says `This is a workaround for <URL of the upstream issue>`.
  - What was done, measured or found, and the designs the code had before,
    are the project's history in Basic Memory.
  - AGENTS.md keeps the conclusion as a standing fact, pinned to the version
    it holds for rather than to a date ("locks within 35 s at 30 fps, in OBS
    33.0.0"). A pitfall stays, stated as the pitfall it is.
- **Name what's supported, not what hasn't been tried.** A README lists the
  configurations a release supports, and anything else is unsupported by
  omission. "Not tried" and "experimental" go stale the day someone tries it,
  in every place that said so.
- **What the code does for an older version is present behavior:**
  `the MSI replaces an installed OpenClockInject`, not `in 0.2.0 it was`.
- **A decision is credited, not dated:** "as the operator decided" keeps a later
  agent from reversing it, and `git log` has the date. Dates already written
  stay.
- **A change that makes any of it untrue updates AGENTS.md and the README in
  the same commit,** and closes its issue with `Fixes #N`.
- **Nothing goes in `.claude/`, `.codex/` or another harness's folder unless
  it's that harness's own:** its settings (`.claude/settings.json`), or what
  the harness itself makes there, such as `.claude/worktrees/`. No plans,
  notes, or history in those folders.
- **Every project keeps a history.** When a piece of work is done, after its
  applies or releases, add an entry: what was done, with the findings a later
  session could use (what a tool really does, what failed and why, what was
  measured and when), not approvals, counts or routine confirmations.
- **History lives in Basic Memory,** project `main`, in
  `areas/<project>-history/`, one note per entry named `<date>.<slug>.md`: the
  date of the work, then its title in lowercase words joined by `-`. The note
  opens with a `# ` title saying what was done. Add a new note for new work;
  edit one only to correct it. Search a project's history before
  investigating something it may already have met. It's never in the
  repository, so a commit never waits on it.
