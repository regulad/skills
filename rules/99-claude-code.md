# Claude Code

These rules name Claude Code's own tools, so only Claude Code loads them.

## Worktrees

- **Use `EnterWorktree` and `ExitWorktree` liberally.** Claude Code tracks
  the worktrees those tools make, which shows the person operating the
  harness more of your work than a worktree made with `git worktree add`.
  This rule is the explicit instruction `EnterWorktree` asks for before it
  is used.
- **To work on `HEAD` or another branch while you are working in a worktree,
  or are inside one `EnterWorktree` made,** expect the harness to block it.
  You have explicit permission to leave with `ExitWorktree` (`keep`), do that
  work, and go back in with `EnterWorktree`'s `path`.
  - `ExitWorktree` never removes a worktree entered with `path`. When its
    work is done, leave it with `keep`, then remove it with
    `git worktree remove`, and its branch locally and on every remote it was
    pushed to.
- **Where a project's own rules don't say how it uses worktrees,** ask Parker
  once per session how to use them there.
