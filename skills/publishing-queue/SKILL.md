---
name: publishing-queue
description: >-
  The operator's publishing queue, the Publishing list in Nextcloud Tasks: when
  to propose a project for it, how to gather what an entry needs, where a
  project may be posted, and how to format and edit entries. Use when a project
  may be worth publishing, and when proposing, adding, scoring or changing an
  entry.
---

# The publishing queue

The queue is the `Publishing` list in the operator's Nextcloud Tasks.

## Proposing a project

When a project with potential mass merchantability has gone gold, propose
adding it: what it does, who would want it, its score and where it could be
posted. Add it only once the operator agrees. Check Basic Memory's
`areas/project-publishing-history/` first, and don't propose again a project
the operator has removed from the queue.

Score it from 00 to 99 for general use, appeal and how current it is.

## Where to post

Posting about a project is unequivocally solicitation, as the operator
decided: never propose or post it to a venue that bans solicitation, such as
`r/Fios`.

<!-- LTeX: rules-=MANY_NN -->
Read each venue's current rules before proposing it, its AI policy above all.
Several bar mostly AI-written software, such as the OBS forum's resources and
vMix's third-party forum.
<!-- LTeX: rules#=MANY_NN -->

## Posting to Reddit

An agent drafts, and the operator posts. Draft the post in a quote block, and
once the operator approves it, they publish it by hand: Reddit forbids an
agent driving a logged-in browser without its approval. A post an AI drafted
or rewrote says so, and no two subreddits get the same or nearly the same
text.

## Posting to MacAdmins

As the operator decided, a Mac project's entry gets one subtask for the
MacAdmins Slack:

- **`Post: MacAdmins Slack #vendor-announce`:** a well-scoped, well-written
  announcement of one new project or release, free or paid: what it does, who
  it's for, and its link. Post it once and cross-post it nowhere, with no link
  to a giveaway, a survey, or anything else that collects personal data.

A project that already has a blog post can also go in `#blog-posts`, as
`Post: MacAdmins Slack #blog-posts`, with a line or two of context rather than
a bare link. The operator won't write posts after the fact, so add no task to
write one.

In other channels, mention a project only where it fits the conversation, and
never by DM without permission. Draft the post in a quote block; it goes out
only as the operator approves it. `regulad-llm-usage` has MacAdmins' AI rules
and the disclosure a post carries. MacAdmins' published rules are the
`README.md` of `macadminsdotorg/codeofconduct` and the Vendor Guidelines that
it links.

## Awesome

As the operator decided, the only awesome lists the queue considers are those
that [`sindresorhus/awesome`](https://github.com/sindresorhus/awesome) links
to. Before you propose one, check that it's still linked there, under its
current name or an old one that GitHub redirects, and read its contribution
rules. Some lists forbid an agent to write any part of a submission. For those,
explain the rules and check eligibility, and leave the writing to the operator.

Five of them had these rules, checked December 28, 2026:

- **`jaywcjlove/awesome-mac`:** one pull request for each addition, title-cased,
  in alphabetical order in its category, saying why it belongs. AI-assisted
  contributions are welcome. Its README comes in four languages, kept in step.
- **`serhii-londar/open-source-mac-os-apps`:** add to `applications.json`, not
  `README.md`, sorted by `title`, with a description that ends in a period. It
  wants a recent commit, a clear English README and a license, and its pull
  request checklist asks for five stars. No AI rule found.
- **`awesome-selfhosted/awesome-selfhosted`** (submit to
  `awesome-selfhosted-data`): free software that is maintained, has working
  install instructions, and was first released more than four months ago.
  Machine-generated contributions get a ban, and its `CONTRIBUTING.md` tells
  agents to write neither the entry nor the pull request.
- **`rust-unofficial/awesome-rust`:** at least 50 stars or 2,000 crates.io
  downloads, in its entry format, sorted alphabetically. No AI rule found.
- **`0PandaDEV/awesome-windows`:** at least 50 stars, and either 30 days old or
  committed to in the last 30. AI-written issues and pull requests are closed,
  and what it calls `vibecoded slop` is rejected. Its `AGENTS.md` tells agents to prepare
  nothing, so the operator does it all.

## Gathering information

- **Candidates:** GraphQL's
  `viewer.repositories(privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER)`,
  25 to a page (100, with release assets, answered HTTP 502). `latestRelease`
  is null for a repository with only pre-releases.
- **Published** means a release, registry package, store listing or live site
  exists. **Shared** means announced or listed somewhere besides the operator's
  GitHub, package sources and website.
- **Registries:** PyPI's JSON API and the crates.io sparse index answer
  `HEAD`. `registry.terraform.io` answers it with 405, so use `GET`. Check a
  name that exists as a control.
- **Signs of sharing:** `repos/<owner>/<repo>/traffic/popular/referrers` (the
  last 14 days), the operator's pull requests and issues in others'
  repositories, their blog, and a web search. None shows posts made by hand, so
  ask.

## Entries

- One task per project, titled `NN Publish: <project>`, `NN` being its
  two-digit score. Its notes start `Priority score: NN/100`, then say where the
  project stands and link its repository. Set `PRIORITY` to
  `round(10 - score / 10)`, kept within 1 to 9.
- One subtask per place, `Post: <place>`. Its notes hold a link and any catch,
  such as a venue where the operator writes the post by hand.
- One subtask `Prerequisites: <what is needed first>`, only if something is.
- Projects combined into one task keep their subtasks apart:
  `Post: <project>: <place>` and `Prerequisites: <project>: ...`.

## Reading and writing tasks

The operator prunes the queue by hand: read it again before any write, change
only tasks still there, and never recreate one. A task the operator has checked
off counts as pruned: don't change it or its subtasks.

The `nextcloud-caldav` MCP lists, creates, edits, completes and deletes tasks.
It can't set a parent or `PRIORITY`, or move a task to another list. For
those, use a logged-in Nextcloud Tasks tab in the operator's browser (in
Claude Code, `javascript_tool` in Claude in Chrome), which they permit for
reading and writing their tasks. Send CalDAV requests from the page with its
`requesttoken` (`OC.requestToken`):

- **List:** `REPORT` with a `calendar-query` and `Depth: 1` on
  `/remote.php/dav/calendars/<user>/<list>/`.
- **Create:** `PUT <uuid>.ics` with `If-None-Match: *`. A subtask carries
  `RELATED-TO;RELTYPE=PARENT:<parent UID>`.
- **Edit:** `GET`, change only what's needed, and `PUT` with `If-Match`.
- **Move:** `MOVE` with `Destination` and `Overwrite: F`, which keeps UIDs and
  parent links.
- **Delete:** subtasks before their parent.

Return only counts and statuses, since the tool blocks raw calendar data. Run
a long batch as a job kept on `window` and poll it: a function declared in one
call may be undefined in the next.
