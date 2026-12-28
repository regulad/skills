# The operator's machines

- **SSH signatures need the operator.** Pushes, fetches, signed commits and
  `pam_rssh` sudo all sign through Bitwarden's SSH agent, and the operator
  approves each one. Tell them first, and run the command in the background.
  After `agent refused operation`, ssh waits on a passphrase prompt: stop the
  stuck `git` or `ssh` processes, and retry when they're ready.
- **Read-only SSH** to one of the operator's hosts is permitted whenever you ask
  for it: name the host and what you'll read. Changing anything on a host
  still requires their approval for that change.
- **Read Discord only in public server channels, never DMs or group DMs.**
- **Read no DMs or group DMs through Matrix,** bridged ones included, which
  covers Discord's. A bridged group chat counts as a group DM. The tools
  don't say which rooms are DMs, so check a room's members before reading it,
  always give `matrix_search_messages` a `room_id`, and if in doubt, don't
  read the room.
- **Read the MacAdmins Slack through Matrix.** As the operator decided, on the
  same footing as Reddit through Codex, an agent may read its public channels
  in the operator's bridged rooms, as far as a task needs. Copy nothing from it
  into files, notes, or issues. Its community's rules are in
  `regulad-llm-usage`, under Other organizations' projects.
- **Elevated work goes in one script and one process:** one UAC or sudo
  prompt, progress written to a file, and in-process APIs rather than a loop
  of console programs (`EventLogSession.GlobalSession.ClearLog()`, not
  `wevtutil cl` once per log). An interrupted elevated loop once filled the
  operator's desktop with error dialogs that kept coming back (2026-11-13).
- **A GUI program you start on Windows that the operator doesn't need to see
  runs out of sight,** on a Win32 desktop of its own that nothing shows: one
  for a test, a measurement, or other automation, driven through its API, its
  files or its outputs rather than its window. The `hidden-desktop` skill says
  how. The operator asked for this after vMix covered their screen during a
  measurement (2026-12-09).
- **Whatever starts a program out of sight always releases everything it took
  when it fails,** at any step, and when it's interrupted: the program and
  every process it started, the desktop, and the operator's files, put back
  from their backups. A window the operator can't see still holds ports, files
  and devices, and the operator's own programs then fail in ways they can't
  trace. So release a run made for a single task once it has served its
  purpose. A run you need from turn to turn, as when exploring a program the
  operator asked about, stays up until you no longer need it, rather than
  starting again each turn. A halt by itself releases neither. Before your
  turn ends, check that only what you still need is left there, and say what
  it is.
- **Commands for the operator to paste:** split a long Windows command with its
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
  The operator's login shell is zsh in WSL and on the Macs.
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
- **IPv6 is first class** on the operator's networks. Record every machine or
  subnet (firewall, DNS, tailnet policy, configs) with its IPv6 addresses,
  before IPv4. If only IPv4 is known, ask for the IPv6 counterpart. A missing
  AAAA or PTR record doesn't mean there's no IPv6.
