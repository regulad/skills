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

Posting about a project is unequivocally solicitation, as Parker determined:
never propose or post it to a venue that bans solicitation, such as
[`r/Fios`](https://www.reddit.com/r/Fios/about/rules/) (checked December 26,
2026).

<!-- LTeX: rules-=MANY_NN -->
Read each venue's current rules before proposing it, its AI policy above all.
Several bar mostly AI-written software, such as
[the OBS forum's resources](https://obsproject.com/forum/threads/forum-resource-and-ip-policy.178569/)
and
[vMix's third-party forum](https://forums.vmix.com/posts/t34149-FORUM-RULES---PLEASE-READ-BEFORE-POSTING)
(checked December 26, 2026).
<!-- LTeX: rules#=MANY_NN -->

As Parker determined, **leave out a venue whose rules may shut the project
out,** not only one that bans it outright, such as one that may remove mostly
AI-written work, or that generally disallows self-promotion without a
moderator's approval.

As Parker determined, that leaves
[`r/rust`](https://www.reddit.com/r/rust/wiki/rules/) out for a mostly
AI-written project: its moderators may remove a submission that appears
AI-generated, and a
[moderator announcement](https://www.reddit.com/r/rust/comments/1qptoes/) says
that work where AI obviously did all the heavy lifting doesn't belong there
(checked December 30, 2026, through Codex).

A veto is the exception. Parker vetoed the OBS forum's bar on resources written
largely with AI, so the forum is a place to post an OBS plugin:
`Post: OBS forum`.

## Posting to Reddit

An agent drafts, and the operator posts. Draft the post in a quote block, and
once the operator approves it, they publish it by hand: Reddit forbids an
agent driving a logged-in browser without its approval
([Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy),
checked December 26, 2026). A post an AI drafted
or rewrote says so, and no two subreddits get the same or nearly the same
text.

**`r/rust`** removes AI-written posts, edited ones included
([rules](https://www.reddit.com/r/rust/wiki/rules/)), so the operator writes
them. A standalone announcement also needs four months of regular development
([No More Code Dumps](https://www.reddit.com/r/rust/comments/1wkmzun/no_more_code_dumps/),
both checked December 29, 2026, through Codex). As Parker determined, a
project's `r/rust` subtask carries the day four months after its first commit
as its start date.

## Posting to MacAdmins

As Parker determined, a Mac project's entry gets one subtask for the
MacAdmins Slack:

- **`Post: MacAdmins Slack #vendor-announce`:** a well-scoped, well-written
  announcement of one new project or release, free or paid: what it does, who
  it's for, and its link. Post it once and cross-post it nowhere, with no link
  to a giveaway, a survey, or anything else that collects personal data.

As Parker determined, leave at least a week between any two posts in
`#vendor-announce`, whatever their projects. The
[Vendor Guidelines](https://github.com/macadminsdotorg/codeofconduct/blob/master/Vendor_Guidelines.md#3-the-vendor-announce-channel)
set no interval, only that posting repeatedly can count as spam (checked
December 29, 2026). A post that has to wait has the first day it can go out as
its subtask's start date.

A project that already has a blog post can also go in `#blog-posts`, as
`Post: MacAdmins Slack #blog-posts`, with a line or two of context rather than
a bare link. The operator won't write posts after the fact, so add no task to
write one.

In other channels, mention a project only where it fits the conversation, and
never by DM without permission. Draft the post in a quote block; it goes out
only as the operator approves it. `regulad-llm-usage` has MacAdmins' AI rules
and the disclosure a post carries. MacAdmins' published rules are its
[code of conduct](https://github.com/macadminsdotorg/codeofconduct/blob/master/README.md)
and the
[Vendor Guidelines](https://github.com/macadminsdotorg/codeofconduct/blob/master/Vendor_Guidelines.md)
that it links (checked December 28, 2026).

## Posting to LinkedIn

As Parker determined, LinkedIn is a place to post, and an entry's subtask for
it is `Post: LinkedIn`. Draft the post in a quote block; it goes out only as
the operator approves it, and never through a browser: LinkedIn's
[User Agreement](https://www.linkedin.com/legal/user-agreement) bars
unauthorized automated posting (checked December 29, 2026). Its
[help page on AI](https://www.linkedin.com/help/linkedin/answer/a1481496)
recommends, without requiring, saying when AI was relied on heavily (checked
December 29, 2026, through a search engine's summary). `regulad-llm-usage` has
the golden example of a post.

## Awesome

As Parker determined, the only awesome lists the queue considers are those
that [`sindresorhus/awesome`](https://github.com/sindresorhus/awesome) links
to. Before you propose one, check that it's still linked there, under its
current name or an old one that GitHub redirects, and read its contribution
rules. Some lists forbid an agent to write any part of a submission. For those,
explain the rules and check eligibility, and leave the writing to the operator.

Five of them had these rules, checked December 28, 2026:

- **[`jaywcjlove/awesome-mac`](https://github.com/jaywcjlove/awesome-mac/blob/master/docs/CONTRIBUTING.md):**
  one pull request for each addition, title-cased, in alphabetical order in its
  category, saying why it belongs. AI-assisted contributions are welcome. Its
  README comes in four languages, kept in step.
- **[`serhii-londar/open-source-mac-os-apps`](https://github.com/serhii-londar/open-source-mac-os-apps/blob/master/CONTRIBUTING.md):**
  add to `applications.json`, not `README.md`, sorted by `title`, with a
  description that ends in a period. It wants a recent commit, a clear English
  README and a license, and its
  [pull request checklist](https://github.com/serhii-londar/open-source-mac-os-apps/blob/master/PULL_REQUEST_TEMPLATE.md)
  asks for five stars. No AI rule found.
- **[`awesome-selfhosted/awesome-selfhosted`](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md)**
  (submit to `awesome-selfhosted-data`): free software that is maintained, has
  working install instructions, and was first released more than four months
  ago. Machine-generated contributions get a ban, and its `CONTRIBUTING.md`
  tells agents to write neither the entry nor the pull request.
- **[`rust-unofficial/awesome-rust`](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md):**
  at least 50 stars or 2,000 crates.io downloads, in its entry format, sorted
  alphabetically. No AI rule found.
- **[`0PandaDEV/awesome-windows`](https://github.com/0PandaDEV/awesome-windows/blob/main/CONTRIBUTING.md):**
  at least 50 stars, and either 30 days old or committed to in the last 30.
  AI-written issues and pull requests are closed, and what it calls
  `vibecoded slop` is rejected. Its
  [`AGENTS.md`](https://github.com/0PandaDEV/awesome-windows/blob/main/AGENTS.md)
  tells agents to prepare nothing, so the operator does it all.

## Depots

A **depot** is a public repository of packages, apps, images, or mods that
people install or download from. Depots are kept apart from the places the
queue posts to.

As Parker sees it, publishing a project to a reputable depot is a full and
total endorsement of it, and takes responsibility, in advance, for the
first-order effects of what's published. So don't propose or suggest submitting
a project to one unless the package has merchantability and Parker understands
the project and its inner workings completely, well enough to maintain it
without an LLM. Only Parker can say so: don't infer it from their commits,
reviews, or approvals.

Parker's own depots, with their own changes, such as their Scoop bucket,
WinGet source and Homebrew tap, are more acceptable places for
experimentation. So are their GitHub releases.

A language's depot fits a library that others would depend on, or a tool that
people would install with that language's package manager.

- **Python, PyPI:** name squatting, empty projects included, gets a project
  removed ([PEP 541](https://peps.python.org/pep-0541/), checked December 28,
  2026).
- **Rust, crates.io:** publishing is generally permanent
  ([The Cargo Book](https://doc.rust-lang.org/cargo/reference/publishing.html),
  checked December 28, 2026).
- **JavaScript and TypeScript, npm:** a published version can't change, and
  unpublishing is restricted after 72 hours
  ([unpublish policy](https://docs.npmjs.com/policies/unpublish), checked
  December 28, 2026).
- **.NET, NuGet:** a package can be unlisted, but not permanently deleted
  ([deleting packages](https://learn.microsoft.com/en-us/nuget/nuget-org/policies/deleting-packages),
  checked December 28, 2026).
- **Java and Kotlin, Maven Central:** a released component can't be altered
  ([FAQ](https://central.sonatype.org/faq/can-i-change-a-component/), checked
  December 28, 2026).
- **Go:** has no depot to submit to, since pkg.go.dev picks up a public module
  from the module proxy ([pkg.go.dev](https://pkg.go.dev/about), checked
  December 28, 2026).

The same bar covers the depots of operating systems, apps, images, and game
mods: `winget-pkgs`, Flathub, Scoop's public buckets such as Nonportable,
Homebrew's core and cask taps, the Nextcloud App Store, Docker Hub, the
Terraform and OpenTofu registries, Canister, Havoc, Nexus Mods, and
GameBanana. The rules of those in the queue are on its entries.

**`winget-pkgs` and Flathub are special cases.** Both accept, and expect,
packaging from people other than a program's author, so a submission there
doesn't vouch for the program as its author would, and the bar above applies
more loosely. An agent may propose one without the operator having that
complete understanding:

- **`winget-pkgs`:** consider each new or corrected manifest for submission,
  other people's programs above all. Check existing packages and pull requests
  first, don't submit a pre-release, and track what's outstanding in
  [`winget-regulad#2`](https://github.com/regulad/winget-regulad/issues/2).
- **Flathub:** as Parker determined, an agent may write a manifest to be
  submitted there, despite Flathub's
  [policy](https://docs.flathub.org/docs/for-app-authors/requirements#generative-ai-policy)
  on AI-written manifests (checked December 29, 2026). It writes it as tersely
  as it can, and shows it to the operator before it's submitted. The project
  discloses its AI use, the commit keeps the agent's trailer, and the
  submission's disclosure names the manifest. Parker writes the commit message,
  the pull request body, and every other text there. One of Parker's own OBS
  plugins that `regulad/flatpak-regulad` serves gets an issue on its repository
  about submitting it.
- **A project's age:** as Parker determined, submit a project to Flathub only
  once it's 60 days old, counted from its first commit. Until then, its subtask
  carries that day as its start date (`DTSTART;VALUE=DATE`).
  [Flathub's checker](https://github.com/flathub-infra/flathub-submission-checker/blob/HEAD/flathub_submission_checker/constants.py)
  flags a first commit under 50 days old (checked December 29, 2026).

Nothing is submitted without the operator's permission.

In an entry, a depot's subtask is titled `Depot: <name>`, not `Post: <place>`.

## Tips

A **tip-based site** publishes what its own writers choose from what readers
send in. As Parker determined, these are fine to include. The only one now is
Hackaday.

In an entry, its subtask is titled `Tip: <place>`, not `Post: <place>`, and its
notes say what the tip needs.

### Hackaday

As Parker determined, a Hackaday tip follows these rules. Sources: their
[tip page](https://hackaday.com/submit-a-tip/),
[advice to tipsters](https://hackaday.com/2021/04/27/how-best-to-get-your-project-on-hackaday/)
and [AI editorial](https://hackaday.com/2026/08/29/same-as-it-ever-was/),
checked December 29, 2026.

- **Scope:** tip a project only when it has something non-obvious to tell,
  such as a hardware build, a reverse-engineered behavior, or a stunt on an
  unlikely platform. A tool that only does its job isn't enough, however
  useful. A small project qualifies when the tip leads with what it
  uncovered.
- **The tip:** email it to `tips@hackaday.com`. An agent drafts it in a quote
  block and sends it, photo attached, once Parker approves. Give a descriptive
  subject, link a public page that says what the project is, why it exists and
  how it works, lead with what their readers would find interesting, keep it
  short, and write no press release. `regulad-llm-usage` has the golden
  example.
- **Photo:** a project that is code needs none, as their writers can make an
  image from logos. Attach one when there's something physical to show. Only a
  real photograph, never generated imagery.
- **Aspect and crop:** 16:9, at least 800x450, and 1920x1080 or more where the
  original allows. Center the subject, so that a square crop keeps it.
- **Before a photo goes out:** strip its metadata, location above all. Look
  over the frame for portraits and faces, screens, names, serial numbers and
  addresses, and crop them out. Crop, rotate and adjust exposure, but make no
  generative edit.

## Non-locations

As Parker determined, these are not worth the effort. Never propose one or add
it to an entry: Changelog News, PyCoder's Weekly, `selfh.st`, Console
(`console.dev`), Terminal Trove, This Week in Rust, iDownloadBlog,
Terraform Weekly, and `discordbotlist.com`, which Parker found is paid for
every slot.

## Gathering information

- **Candidates:** GraphQL's
  `viewer.repositories(privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER)`,
  25 to a page (100, with release assets, answered HTTP 502). `latestRelease`
  is null for a repository with only pre-releases.
- **Published** means a release, depot package, store listing or live site
  exists. **Shared** means announced or listed somewhere besides the operator's
  GitHub, package sources and website.
- **Name lookups:** PyPI's JSON API and the crates.io sparse index answer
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
- One subtask per place other than a [depot](#depots): `Tip: <place>` for a
  [tip-based site](#tips), otherwise `Post: <place>`. Its notes hold a link and
  any catch, such as a venue where the operator writes the post by hand.
- One subtask `Prerequisites: <what is needed first>`, only if something is.
- A subtask for a venue with a minimum age carries the first day the project
  qualifies as its start date (`DTSTART;VALUE=DATE`).
- Projects combined into one task keep their subtasks apart:
  `Post: <project>: <place>` (`Tip:` and `Depot:` likewise) and
  `Prerequisites: <project>: ...`.
- As Parker determined, **remove an entry that has no `Post:`, `Tip:` or
  `Depot:` subtask left.**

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
- **Edit:** `GET` with `cache: 'no-store'`, as a copy the browser cached from
  an earlier edit has stale content and a stale ETag, change only what's
  needed, and `PUT` with `If-Match`.
- **Move:** `MOVE` with `Destination` and `Overwrite: F`, which keeps UIDs and
  parent links.
- **Delete:** subtasks before their parent.

Return only counts and statuses, since the tool blocks raw calendar data. Run
a long batch as a job kept on `window` and poll it: a function declared in one
call may be undefined in the next.
