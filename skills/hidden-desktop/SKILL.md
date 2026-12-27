---
name: hidden-desktop
description: >-
  How to run a GUI program on the operator's Windows machines out of their
  sight, on a Win32 desktop that nothing shows, how to send its sound to the
  beamdump sink instead of their speakers, and how to leave nothing behind on
  it, whatever fails. Use before starting a GUI program for a test, a
  measurement or any automation that the operator doesn't need to watch,
  before writing a script that does, or one that drives its windows, and
  before any automated run that can make sound, a headless browser's included.
---

# Running a GUI program out of sight on Windows

A GUI program an agent starts for a test, a measurement, or other automation
runs on a Win32 desktop of its own, which nothing ever shows, so that it
doesn't cover the operator's screen while they work. The operator asked for
this on 2026-12-09, after vMix took over their screen during the interposer's
measurements, where it was worked out (`test/measure/hidden-desktop.ps1`,
`start-vmix.ps1`, `stop-vmix.ps1` and `ui/window.ps1` in the interposer's
repository).

Two things are called desktops. A **virtual desktop** is what Task View
shows, and only arranges windows. A **desktop object** is a Win32 object that
holds windows, menus and hooks, made with `CreateDesktopW`. They aren't the
same thing, as Microsoft's Windows SDK team answered under its post cited
below. This skill uses a desktop object.

## When

- **Use it** for any GUI program you start that the operator doesn't need to
  see, driven through something other than its window: an API (vMix's HTTP
  API), its files, its outputs (a recording, a stream, a virtual device). For
  a setting it has no API for, drive its windows from a helper on the same
  desktop (Driving its windows, below).
- **Not for** a program the operator asked to see, or one whose window is what
  you're testing. Elevated programs weren't tried (below).
- **Not for** a program whose window another program captures through DWM,
  such as Windows Graphics Capture or vMix's Local Desktop Capture: it fails
  there (Tried, and not, below).

## Send its sound to beamdump

Out of sight isn't out of earshot: a program on a hidden desktop plays through
the operator's speakers like any other, and so does a headless browser. So a
run that can make sound plays it into **beamdump**, a sink that plays nowhere,
as the operator decided. On 2026-12-26 an agent's browser tests played a test
tone over the operator's work.

- **On Windows** it's the speaker `Speakers (beamdump)`, from
  regulad/beamdump, whose `beamdump` service keeps it attached. Set it as the
  program's own output device, as for vMix's Master Output and Headphones.
- **On Linux** it's the PipeWire sink `beamdump`, from regulad/dotfiles. Start
  the program with `PIPEWIRE_NODE=beamdump` if it's a PipeWire client, or
  `PULSE_SINK=beamdump` if it's a PulseAudio one.
- **Check that it's there before starting anything:**
  `Get-PnpDevice -Class AudioEndpoint -PresentOnly` lists
  `Speakers (beamdump)`, and `pactl list short sinks` lists `beamdump`. A
  program told to use a device that's missing may fall back to the default one
  without a word.
- **Never make beamdump the default device.** Everything the operator plays
  would go into it and be lost.
- **Firefox,** Playwright's included, takes the preference
  `media.cubeb.output_device`, set to `Speakers (beamdump)`, for Web Audio
  (`dom/media/GraphDriver.cpp`). It uses the default device when no device has
  that name. Tried with Playwright's Firefox 162.0.1 (2026-12-26): a tone
  played into beamdump, and the session it also opened on the default speakers
  stayed silent.
- **Chromium** under Playwright is muted when headless (`--mute-audio`,
  playwright-core 1.66.1). Pass that flag when you start it any other way.
- **A program with no setting for its output device:** mute it, or ask the
  operator before running it. Windows has no documented way to set another
  program's output device.

## Release everything, whatever happens

<!-- LTeX: rules-=IF_OF -->
A program left running there is one the operator can't see. It still holds its
ports, files and devices, and the operator's own programs then fail in ways
they can't trace: a second vMix can't take port 8088 while a hidden one holds
it.
<!-- LTeX: rules#=IF_OF -->

- **Every way out of a start releases what it took:** success, a failure at
  any step, and an interruption. Write the start as `try` and `finally`, with
  a flag set only once the program is up, and clean up in `finally` when the
  flag isn't set. In PowerShell, an interruption (Ctrl+C, or a stopped
  pipeline) skips `catch` but runs `finally`.
- **What to release:**
  - the program, and every process it started;
  - every helper you started on its desktop (Driving its windows, below);
  - the desktop handle, with `CloseDesktop`: `CloseHandle` fails on one with
    `ERROR_INVALID_HANDLE` and leaves the desktop open (tested on Windows 11,
    build 26300);
  - every file you backed up for it, put back (It still runs as the operator,
    below).
- **Check that it's gone by the desktop, not by the process list.** The
  desktop exists only while a handle to it is open or a thread runs on it,
  so once `OpenDesktopW` fails for its name, nothing is left. A process list
  isn't proof: an exited process stays listed while any handle to it is
  open, as a script's own `Get-Process` result keeps it.
- **If the desktop outlives the stop,** list its windows (While it runs,
  below), stop the processes that own them, and check again. If it's still
  there, fail, and name what's left.
- **Make that stop find the helpers too.** A helper with no window, such as
  a console helper started with `CREATE_NO_WINDOW`, still holds the desktop,
  and a list of the desktop's windows can't show it. So the stop script also
  stops processes by something only the helpers have: the interposer's
  `stop-vmix.ps1` stops any `pwsh` whose command line names its helpers'
  folder. This is a design rule, not an observed failure.
- **A program may hold files for a moment after it exits,** so removing the
  run's temporary folder right after stopping it can fail. It did, silently
  (`-ErrorAction SilentlyContinue`), and left 1.25 GB of recordings on a RAM
  disk across 13 runs (2026-12-09). Retry the removal for a bounded time,
  and report it if it still fails. Never swallow the error.
- **Never cut off the pipeline of a script whose cleanup must run.**
  A run in a child `pwsh`, piped to `Select-Object -First 3`, never
  finished: the program, its sender and the desktop stayed up until it was
  stopped by hand (2026-12-09). Most likely the child blocked writing output
  that nobody read anymore, so it never reached its cleanup. Redirect the
  output to a temporary file
  (`*> $file`, from `New-TemporaryFile`), and read it afterward.
- **Release a run once it has served its purpose,** and check that its desktop
  is gone. A run made for a single task ends with that task. A run you need
  from turn to turn, as when you explore a program the operator asked about,
  stays up until you no longer need it, rather than starting again each turn.
  A halt by itself stops nothing, and the operator can tell you to stop a run
  at any time.
- **Before your turn ends,** check that only what you still need is running,
  and list it under `Background tasks active now` in your handback, the
  message that ends your turn: the operator works on the machine between
  turns.
- **Refuse to start over leftovers:** while the desktop still exists, or a
  backup from an earlier run is still beside its file, stop and say what's
  left, rather than start a second copy or overwrite the backup.

## Why not a Task View virtual desktop

- **Windows has no public API to make or switch to one.**
  `IVirtualDesktopManager` has only `IsWindowOnCurrentVirtualDesktop`,
  `GetWindowDesktopId` and `MoveWindowToDesktop`, and a desktop's ID comes
  only from a window already on it.
- **`MoveWindowToDesktop` moves only the caller's own windows.** Microsoft's
  Windows SDK team wrote that moving a window to another virtual desktop
  with these functions "will not work for windows that your process doesn't
  own" (Virtual Desktop Switching in Windows 10, 2015). The API's own page
  doesn't say. Raymond Chen's "Virtual desktops are an end-user window
  management feature, not a programmatic one" (The Old New Thing,
  2020-11-23) says they are "for end users to organize their windows, not
  for other programs to organize the windows."
- So the operator would have to move the window by hand at every start. Tools
  that drive the undocumented `IVirtualDesktopManagerInternal` change with
  each Windows build: don't use them.

## How

1. **Make a desktop** in the interactive window station, `WinSta0`, with
   `CreateDesktopW` and `GENERIC_ALL`. If one of that name exists, it
   returns that one (Microsoft's page for `CreateDesktopW`). Name it after
   the task, so that two tasks never share one.
2. **Start the program on it** with `CreateProcessW`, setting its
   `STARTUPINFO.lpDesktop` to `WinSta0\<name>`.
3. **Hold the desktop handle until the program has attached to it,** then
   close it. `CreateProcessW` returns before the program's first thread
   reaches the desktop, and a desktop closed before then is destroyed: the
   program exits as it starts (`winver.exe` did). `WaitForInputIdle` waits
   until a GUI program waits for input, by which time it has attached. It
   returns at once for a console program (Microsoft's page for it), so this
   covers GUI programs only (for a console program, see A script and what
   it starts, below).
4. **Wait on the program's own interface,** its API or a file it writes,
   with a deadline, never on its window: from your desktop it has none.
   `Process.MainWindowHandle` is 0, and tools that look a window up by its
   title, such as FFmpeg's `gdigrab`, don't find it.

From PowerShell, dot-sourced by the scripts that start and stop the program:

```powershell
if (-not ('HiddenDesktop' -as [type])) {
    Add-Type -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Runtime.InteropServices;
using System.Text;

public static class HiddenDesktop {
    [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
    struct STARTUPINFO {
        public int cb; public string lpReserved; public string lpDesktop; public string lpTitle;
        public int dwX, dwY, dwXSize, dwYSize, dwXCountChars, dwYCountChars, dwFillAttribute, dwFlags;
        public short wShowWindow, cbReserved2; public IntPtr lpReserved2, hStdInput, hStdOutput, hStdError;
    }
    [StructLayout(LayoutKind.Sequential)]
    struct PROCESS_INFORMATION { public IntPtr hProcess, hThread; public int dwProcessId, dwThreadId; }
    delegate bool EnumWindowsProc(IntPtr window, IntPtr parameter);

    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    static extern IntPtr CreateDesktopW(string name, IntPtr device, IntPtr devmode, uint flags, uint access, IntPtr attributes);
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    static extern IntPtr OpenDesktopW(string name, uint flags, bool inherit, uint access);
    [DllImport("user32.dll")] static extern bool CloseDesktop(IntPtr desktop);
    [DllImport("user32.dll")] static extern bool EnumDesktopWindows(IntPtr desktop, EnumWindowsProc callback, IntPtr parameter);
    [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr window);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowTextW(IntPtr window, StringBuilder text, int count);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetClassNameW(IntPtr window, StringBuilder text, int count);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr window, out int processId);
    [DllImport("user32.dll")] static extern uint WaitForInputIdle(IntPtr process, uint milliseconds);
    [DllImport("kernel32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    static extern bool CreateProcessW(string application, StringBuilder commandLine, IntPtr processAttributes,
        IntPtr threadAttributes, bool inheritHandles, uint flags, IntPtr environment, string directory,
        ref STARTUPINFO startup, out PROCESS_INFORMATION information);
    [DllImport("kernel32.dll")] static extern bool CloseHandle(IntPtr handle);

    const uint GENERIC_ALL = 0x10000000;
    const uint DESKTOP_READOBJECTS = 0x0001, DESKTOP_ENUMERATE = 0x0040;
    const uint CREATE_NO_WINDOW = 0x08000000;

    static PROCESS_INFORMATION Create(string desktop, string application, string commandLine, string directory, uint flags) {
        var startup = new STARTUPINFO();
        startup.cb = Marshal.SizeOf(typeof(STARTUPINFO));
        startup.lpDesktop = @"WinSta0\" + desktop;
        PROCESS_INFORMATION information;
        if (!CreateProcessW(application, new StringBuilder(commandLine), IntPtr.Zero, IntPtr.Zero,
                false, flags, IntPtr.Zero, directory, ref startup, out information))
            throw new Win32Exception(Marshal.GetLastWin32Error(), "CreateProcessW");
        CloseHandle(information.hThread);
        return information;
    }

    // Makes the desktop, or opens it if it exists, starts the command on it,
    // and returns the process's ID. Closes the desktop handle on every path.
    public static int Start(string desktop, string application, string commandLine, string directory) {
        IntPtr handle = CreateDesktopW(desktop, IntPtr.Zero, IntPtr.Zero, 0, GENERIC_ALL, IntPtr.Zero);
        if (handle == IntPtr.Zero) throw new Win32Exception(Marshal.GetLastWin32Error(), "CreateDesktopW");
        try {
            PROCESS_INFORMATION information = Create(desktop, application, commandLine, directory, 0);
            // This handle keeps the desktop alive until the program's thread
            // has attached to it.
            WaitForInputIdle(information.hProcess, 30000);
            CloseHandle(information.hProcess);
            return information.dwProcessId;
        } finally {
            CloseDesktop(handle);
        }
    }

    // Opens a desktop that exists, never making one. Hold the handle while a
    // helper runs on the desktop, and release it with Close.
    public static IntPtr Open(string desktop) {
        IntPtr handle = OpenDesktopW(desktop, 0, false, GENERIC_ALL);
        if (handle == IntPtr.Zero) throw new Win32Exception(Marshal.GetLastWin32Error(), "OpenDesktopW " + desktop);
        return handle;
    }

    public static void Close(IntPtr handle) { CloseDesktop(handle); }

    // Starts a console program on the desktop with no console window. Without
    // CREATE_NO_WINDOW, Windows 11 may hand the console to Windows Terminal,
    // a process of its own, which lpDesktop doesn't bind, so its window would
    // likely open where the operator sees it (inferred, not observed).
    public static int StartConsoleless(string desktop, string application, string commandLine, string directory) {
        PROCESS_INFORMATION information = Create(desktop, application, commandLine, directory, CREATE_NO_WINDOW);
        CloseHandle(information.hProcess);
        return information.dwProcessId;
    }

    // Whether anything still holds the desktop.
    public static bool Exists(string desktop) {
        IntPtr handle = OpenDesktopW(desktop, 0, false, DESKTOP_READOBJECTS);
        if (handle == IntPtr.Zero) return false;
        CloseDesktop(handle);
        return true;
    }

    // Its visible windows, as "<process ID>\t<class>\t<title>".
    public static List<string> Windows(string desktop) {
        var found = new List<string>();
        IntPtr handle = OpenDesktopW(desktop, 0, false, DESKTOP_READOBJECTS | DESKTOP_ENUMERATE);
        if (handle == IntPtr.Zero) return found;
        try {
            EnumDesktopWindows(handle, (window, parameter) => {
                if (!IsWindowVisible(window)) return true;
                int id; GetWindowThreadProcessId(window, out id);
                var title = new StringBuilder(256); GetWindowTextW(window, title, title.Capacity);
                var type = new StringBuilder(256); GetClassNameW(window, type, type.Capacity);
                found.Add(id + "\t" + type + "\t" + title);
                return true;
            }, IntPtr.Zero);
        } finally {
            CloseDesktop(handle);
        }
        return found;
    }
}
'@
}
```

The start, with its cleanup on every other way out. `Stop-Hidden` stands
for the script's stop: the program and the processes it started, the files
put back, then the desktop checked as above.

```powershell
if ([HiddenDesktop]::Exists($desktop)) { throw "WinSta0\$desktop still exists: something from an earlier run is on it." }
$started = $false
try {
    # Back up the files the program writes here (It still runs as the operator).
    $id = [HiddenDesktop]::Start($desktop, $exe, "`"$exe`" `"$argument`"", (Split-Path -LiteralPath $exe))
    # Wait here for its API or a file it writes, and throw at the deadline.
    $started = $true
} finally {
    if (-not $started) { Stop-Hidden }
}
```

The command line repeats the program's path as its first word, quoted, as
`CreateProcessW` expects.

## While it runs

- **Never call `SwitchDesktop`.** It would make that desktop the one the
  operator's screen and keyboard are on, with no taskbar and nothing to switch
  back.
- **Nothing can answer a dialog there,** short of a helper (Driving its
  windows, below), and a program blocked on one may still look alive through
  its API. When it stops responding as expected,
  list the desktop's visible windows (`Windows` above). Both vMix's and
  `winver.exe`'s desktops held, beside the program's own window, two of its
  windows of the classes `UAC_InputIndicatorOverlayWnd` and
  `UAC Input Indicator`. Those are Windows' text input indicator, not
  consent prompts.
- **See what it shows through the program itself,** where it can export
  it: vMix's API wrote PNGs of what it rendered (`SnapshotInput`,
  `Snapshot`).
- **Or capture its window from a helper on the desktop,** with
  `PrintWindow` and `PW_RENDERFULLCONTENT` (2). The helper's thread must be
  per-monitor DPI aware first, with `SetThreadDpiAwarenessContext(-4)`
  (`DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2`), or the image is scaled
  wrong. Video panes that the GPU rendered came out as solid blue.

## Driving its windows

A program may have no API for what you need: vMix 30 adds a Replay input only
through its Add Input window. A helper on the program's desktop can drive its
windows, as nothing from outside can.

- **Input from outside goes to the input desktop, the one the operator sees:**
  `SendInput` can't reach this one (from its documentation; not tried), and
  `SwitchDesktop` must never make it the input desktop (above).
- **Run a helper process on the same desktop** that sends or posts window
  messages to the program's windows: `CreateProcessW` with
  `STARTUPINFO.lpDesktop` set to `WinSta0\<name>`, as for the program. Start a
  console helper, such as `pwsh`, with `CREATE_NO_WINDOW` (`StartConsoleless`
  above), so that it has no console window. Without it, Windows 11 may hand
  the console to Windows Terminal, a process `lpDesktop` doesn't bind, whose
  window would then open where the operator sees it (inferred, not observed).
- **The launcher holds a handle to the desktop while the helper runs:**
  `Open`, which is `OpenDesktopW`, never `CreateDesktopW`, so that a desktop
  that's gone is an error, not a new one to clean up. It stops the helper at
  a deadline, and closes the handle with `CloseDesktop` in `finally`.
- **Post, don't send, anything that may open a modal window,** since
  `SendMessage` blocks until the modal window closes. Send the rest with
  `SendMessageTimeoutW`, `SMTO_ABORTIFHUNG` and a deadline of 5 s, and throw
  when it fails, so that a hung program can't hang the helper.
- **Close the program by posting `WM_CLOSE` to its own window,** found by
  its class and title, as its close button would. `Process.CloseMainWindow()`
  closed nothing, run from a helper on the desktop: the text input
  indicator's windows (While it runs, above) belong to the program's
  process, and `MainWindowHandle` was most likely one of them (inferred, not
  checked). OBS 33.0.3 closed cleanly once its `Qt6111QWindowIcon` window,
  whose title starts with `OBS `, was posted `WM_CLOSE` (2026-12-14).
- **Which messages work** (vMix 30.0.0.38's WinForms controls, 2026-12-09).
  A notification to a control's parent is `WM_COMMAND`, with the code in the
  high word of `wParam`, the control's ID (`GetDlgCtrlID`) in the low word,
  and the control's handle in `lParam`.
  - The program's own owner-drawn or custom buttons ignored `BM_CLICK` and a
    `BN_CLICKED` to their parent. They answered only a posted `WM_MOUSEMOVE`,
    `WM_LBUTTONDOWN` (`wParam` `MK_LBUTTON`) and `WM_LBUTTONUP` at the
    control's client center. A standard dialog's OK and Cancel buttons
    answered `BM_CLICK` or a posted click.
  - A list box: `LB_SETCURSEL`, then `LBN_SELCHANGE` to the parent.
  - A combo box: `CB_SETCURSEL`, then post `CBN_SELENDOK` (9) and
    `CBN_SELCHANGE` (1) to the parent, in that order. WinForms reflects them
    to the control, which raises `SelectionChangeCommitted`,
    `SelectedValueChanged` and `SelectedIndexChanged`. A posted mouse click
    on a combo box destroyed its handle: the next message failed with error
    1400 (invalid window handle).
  - Edit text: `WM_SETTEXT`.
- **Read another process's control text with `WM_GETTEXTLENGTH` and
  `WM_GETTEXT`,** sent through `SendMessageTimeoutW`. `GetWindowText`
  returned an empty string for another process's edit and combo controls: it
  returns only the caption the system stores. For items, use
  `CB_GETLBTEXTLEN` and `CB_GETLBTEXT`, or `LB_GETTEXTLEN` and
  `LB_GETTEXT`. `WM_GETTEXT` takes the buffer's size in `wParam`, and the
  item messages take the index.
- **Prefer window messages to UI Automation.** It showed the window tree,
  but `SelectionItemPattern.Select` on a combo box item reverted when the
  combo box collapsed.

## A script and what it starts

A test that starts programs of its own can run on the desktop itself.
ChronoTV's release test does, with Windows Sandbox
(`test/sandbox/hidden-desktop.ps1`, `host.ps1` and `stop.ps1` in its
repository).

- **A script can move itself there.** A process started without `lpDesktop`
  lands on the desktop of the process that starts it, so a console program
  started on the hidden desktop takes everything it starts with it. Given the
  caller's standard handles (`STARTF_USESTDHANDLES`), it writes to the
  caller's console and opens none. `WaitForInputIdle` returns at once for
  it, so hold the desktop handle for the whole run instead, and close it in
  `finally`.
- **Packaged apps follow to the desktop, but leave the job.** Windows
  Sandbox's server and window (0.8.114.0) opened there, and ending the run's
  job object didn't end them. Record what you start by ID, and stop those.
- **Stop a virtual machine through its own server.** Ending Windows
  Sandbox's server while a sandbox ran left its virtual machine running,
  where a new server couldn't list it. `wsb stop` first, and end the server
  only once it lists none.
- **The desktop lasts as long as any process on it.** Windows Sandbox's
  server stays for minutes after its last sandbox, so a run ends it, then
  checks the desktop is gone.

## It still runs as the operator

- **The program reads and writes the operator's own profile:** its settings,
  recent files and autosaves. vMix 30 rewrote its `user.config` seconds
  after starting, and its `%APPDATA%\last.vmix` while it ran, which replaced
  the operator's last preset with a test's (2026-12-09). Out of sight, nothing
  showed it happening.
- **Before starting it, back up every file it writes; after stopping it,
  put them back.** Find them by comparing timestamps and hashes of the
  profile before and after a run that does all that the real one will,
  windows included, not only a start. Keep each backup beside its file,
  durably, not in a temporary folder that a reboot clears.
- **It writes into the operator's other data, not only its settings.** vMix's
  Add Input window opened the operator's last Replay session folder, under
  `%LOCALAPPDATA%`, and saved the window's choices into that session's file as
  they were made, though the input was then created elsewhere (2026-12-09). So
  the list must cover any data the program may open by default.
- **Where the program can run on settings of its own,** a portable mode or
  a flag naming its settings folder, use that instead.
- **One instance at a time:** check that the operator's own copy isn't running
  before starting one (vMix holds port 8088), and stop only what you
  started.

## Tried, and not

- **Tried** on Windows 11 Pro, build 26300 (2026-12-09), with vMix
  30.0.0.38 and `winver.exe`. Neither showed a window on the operator's screen.
  vMix's HTTP API answered, it decoded SRT streams and rendered them. A
  start that failed at its deadline stopped vMix, put its files back with
  the same hashes, and left no desktop. A start of a program that doesn't
  exist left no desktop either.
- **Also tried** with vMix (2026-12-09): a `pwsh` helper on its desktop,
  started with `CREATE_NO_WINDOW`, clicking, selecting and typing in its
  windows, reading their text, and capturing them with `PrintWindow`; and UI
  Automation of them (Driving its windows, above).
- **With OBS 33.0.3** (2026-12-14): a portable copy ran a script on the
  desktop, and a helper there closed it (Driving its windows, above).
- **With Windows Sandbox,** in ChronoTV's release test (2026-12-09):
  PowerShell 7 as a console program that moved itself there, and Windows
  Sandbox, a packaged app, started from it (A script and what it starts,
  above). One sandbox window in three never signed its user in, so a start
  retries.
- **Tried, and failed: Windows Graphics Capture of a window there.** DWM
  composes only the desktop on screen, so a window on this one has no frame
  in it. FFmpeg 9.1's `gfxcapture`, run on the same desktop, found
  `ffplay`'s window there but failed to set up: `Failed to get valid window
  rect`, then `CreateFreeThreaded` failed with `E_INVALIDARG`. The same
  filter captured the visible monitor at once (Windows 11 build 26300,
  2026-12-10).
- **Not tried:** elevated programs, other DWM capture of a window on that
  desktop, `SendInput` to it, and a screenshot of the whole desktop.

## Sources

- Microsoft Learn: [`CreateDesktopW`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-createdesktopw),
  [`CloseDesktop`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-closedesktop),
  [`WaitForInputIdle`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-waitforinputidle),
  [`IVirtualDesktopManager::MoveWindowToDesktop`](https://learn.microsoft.com/windows/win32/api/shobjidl_core/nf-shobjidl_core-ivirtualdesktopmanager-movewindowtodesktop),
  [`SendMessageTimeoutW`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-sendmessagetimeoutw),
  [`PrintWindow`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-printwindow),
  [`SetThreadDpiAwarenessContext`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-setthreaddpiawarenesscontext),
  [process creation flags](https://learn.microsoft.com/windows/win32/procthread/process-creation-flags)
  (`CREATE_NO_WINDOW`).
- Windows SDK team, [Virtual Desktop Switching in Windows 10](https://learn.microsoft.com/archive/blogs/winsdk/virtual-desktop-switching-in-windows-10)
  (2015, archived on Microsoft Learn), and its comments on desktop objects.
- Raymond Chen, [Virtual desktops are an end-user window management feature, not a programmatic one](https://devblogs.microsoft.com/oldnewthing/20201123-00/?p=104476)
  (The Old New Thing, 2020-11-23).
