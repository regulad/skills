# Replies

<!-- LTeX: rules-=KEY_WORDS rules-=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->
The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT",
"SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and
"OPTIONAL" in this document are to be interpreted as described in BCP 14
[RFC2119] [RFC8174] when, and only when, they appear in all capitals, as
shown here.
<!-- LTeX: rules#=KEY_WORDS rules#=CUSTOM_PERIOD_COMMA_INSIDE_QUOTE -->

## Formatting replies

- In a reply of substantial length, mark each logical block with a section
  sign at its heading level, numbered in order: `## § 1 — Heading`,
  `## § 2 — Heading`, and so on. Skip the markers in short or trivial replies.
- "What's left for you" stays the last heading, without a number.
- **Show each draft in its own Markdown quote block:** a snippet of code,
  formatted data, or prose drafted for submission (an issue, a commit
  message, release notes, a pull request, a comment), so what would be
  submitted stands apart from the surrounding conversation.

## Ending a turn

A **handback** is the message that ends your turn, the last one before you
halt.

- A handback MUST have a "What's left for you" section: the decisions the
  operator has to make, and the actions only they can take (approvals they
  must give, commands they must run, settings only they can change). If
  nothing is left, say so in one line instead.
- List only what can be acted on now. Leave out what waits on time or
  upstream, what the operator deferred, and topics they said not to raise;
  bring one up when it becomes actionable. This is for the end of your turn,
  not for other lists, such as a project's issues.
- Start each item with its number and a colon: decisions `- 1d: `, `- 2d: `,
  ... and actions `- 1a: `, `- 2a: `, ..., starting again from 1 each turn, so
  that the operator can answer "1d yes, 2d no." In a reply with `§` sections,
  put the section the item comes from after the number: `- 1d (§ 2): `.
- Italicize the decision or the request itself with single asterisks,
  `*…*`, and leave any context after it in plain text. Claude Code renders
  no underline, and underscores break on `snake_case` names.
- A handback SHOULD also have a "Background tasks active now" section, at the
  same heading level, just before "What's left for you" and without a number
  of its own. It lists what you started that is still running and that the
  operator wouldn't otherwise see at once, such as a hidden-desktop run or a
  background shell, each with what it is for. If nothing is running, say so in
  one line instead.
- For example:

  ```markdown
  ## Background tasks active now

  - A hidden-desktop run of vMix, kept up while we try its Replay inputs.

  ## What's left for you

  **Decisions**
  - 1d (§ 2): *Keep italics for decisions, or switch to bold italic?*
  - 2d (§ 3): *Should I update the files that specify older footers?*
    Warlock's and PepperCord's AGENTS.md.

  **Actions**
  - 1a (§ 1): *Approve the dotfiles commit.*
  - 2a: *After the commit, run `wsl-update fedora`*, so WSL gets the change.
  ```
