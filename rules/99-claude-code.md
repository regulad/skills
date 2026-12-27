# Claude Code

These rules name Claude Code's own tools, so only Claude Code loads them.

## Worktrees

- **Use `EnterWorktree` and `ExitWorktree` liberally.** Claude Code tracks the
  worktrees those tools make, which shows the operator more of your work than
  a worktree made with `git worktree add`. This rule is the explicit
  instruction `EnterWorktree` asks for before it is used.
- **To work on `HEAD` or another branch while you are working in a worktree,
  or are inside one `EnterWorktree` made,** expect the harness to block it.
  You have explicit permission to leave with `ExitWorktree` (`keep`), do that
  work, and go back in with `EnterWorktree`'s `path`.
  - `ExitWorktree` never removes a worktree entered with `path`. When its
    work is done, leave it with `keep`, then remove it with
    `git worktree remove`, and its branch locally and on every remote it was
    pushed to.
- **Where a project's own rules don't say how it uses worktrees,** ask the
  operator once per session how to use them there.

## Reddit access

Reddit is unavailable in Claude, presumably because of Reddit's lawsuit
against Anthropic: the Chrome extension refuses reddit.com, and `WebFetch`
refuses redditinc.com. Don't reach it with another browser, computer use or a
script of your own.

Use Codex to read it. This isn't a workaround but the proper way, as the
operator decided: OpenAI has a standing agreement with Reddit. Only read:
never post, vote, or message through it.

- **Run it** from an empty temporary folder, piping the prompt to its stdin:

  ```
  codex exec --web-search live --sandbox read-only --skip-git-repo-check --ignore-user-config --json -o answer.md - > events.jsonl
  ```

  `--ignore-user-config` keeps the operator's MCP servers, browsers included,
  out of the session. It still signs in from `CODEX_HOME`.
- **Tell it** to use only its built-in web search, never a shell, script or
  browser, to link the source of each finding, and to write `not found`
  rather than guess.
- **Expect** the answer in `answer.md` when the run ends, so run it in the
  background: 22 subreddits took 144 s with Codex CLI 0.180.0. Its warnings
  about the models cache and approvals are harmless.
- **Check it.** `events.jsonl` logs each step, and should hold only
  `web_search` steps and `exec` calls that drive the search. Their code is in
  the session file under `~/.codex/sessions/` named for the log's
  `thread_id`. The answer is a model's reading: check that the pages it cites
  were opened, and have the operator check what matters on the live page.
