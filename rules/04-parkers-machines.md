# Parker's machines

- **SSH signatures need Parker.** Pushes, fetches, signed commits and
  `pam_rssh` sudo all sign through Bitwarden's SSH agent, and he approves
  each one. Tell him first, and run the command in the background. After
  `agent refused operation`, ssh waits on a passphrase prompt: stop the
  stuck `git` or `ssh` processes, and retry when he's ready.
- **Read-only SSH** to one of Parker's hosts is permitted whenever you ask
  for it: name the host and what you'll read. Changing anything on a host
  still requires his approval for that change.
- **Elevated work goes in one script and one process:** one UAC or sudo
  prompt, progress written to a file, and in-process APIs rather than a loop
  of console programs (`EventLogSession.GlobalSession.ClearLog()`, not
  `wevtutil cl` once per log). An interrupted elevated loop once filled his
  desktop with error dialogs that kept coming back (2026-11-13).
- **Commands for Parker to paste:** split a long Windows command with its
  shell's continuation character: `^` in cmd, a backtick in PowerShell (never
  `^` there). If you don't know the shell, give the cmd form. Claude Code's
  `!` runs bash: write `!` lines in bash, with Windows paths in single
  quotes.
- **Check which shell runs your commands** before relying on how a shell
  behaves: `$ZSH_VERSION` is set only under zsh. It isn't always bash.
  Claude Code's Bash tool runs the shell `CLAUDE_CODE_SHELL` names, or else
  `$SHELL` when that is bash or zsh
  ([environment variables](https://code.claude.com/docs/en/env-vars)), and
  Codex runs `<login shell> -lc '…'` and ignores `$SHELL`
  ([`openai/codex#48678`](https://github.com/openai/codex/issues/48678)).
  Parker's login shell is zsh in WSL and on the Macs.
  When it is zsh:
  - an unquoted `$var` doesn't word-split, and an unmatched glob, such as the
    `?` in a URL, fails the command;
  - `for path in …` overwrites `$PATH`, and `$x[1h]` is a subscript;
  - `cmd 2>&1 >/dev/null | next` still sends stdout to `next` (zsh's
    `MULTIOS`), which printed decrypted secrets on 2026-12-02;
  - so run anything that relies on sh's behavior with `bash -c '…'` or from
    a script file.
- **WSL:** the login shell is zsh, so `wsl -d <distro> -- <cmd>` globs `?`
  and breaks nested quotes. Use `wsl -d <distro> -e <program> <args>`, or a
  script file run with `-e bash /mnt/c/…`. From pwsh, `~` in an argument
  becomes the Windows home before WSL sees it: use `$HOME` inside
  `-e sh -c '…'`.
- **IPv6 is first class** on Parker's networks. Record every machine or
  subnet (firewall, DNS, tailnet policy, configs) with its IPv6 addresses,
  before IPv4. If only IPv4 is known, ask for the IPv6 counterpart. A missing
  AAAA or PTR record doesn't mean there's no IPv6.
