---
name: hidden-desktop
description: >-
  How to run a GUI program on Parker's Windows machines out of his sight, on
  a Win32 desktop that nothing shows, and how to leave nothing behind on it,
  whatever fails. Use before starting a GUI program for a test, a
  measurement or any automation that Parker doesn't need to watch, and
  before writing a script that does.
---

# Running a GUI program out of sight on Windows

A GUI program an agent starts for a test, a measurement, or other automation
runs on a Win32 desktop of its own, which nothing ever shows, so that it
doesn't cover Parker's screen while he works. He asked for this on
2026-12-09, after vMix took over his screen during the interposer's
measurements, where it was worked out (`test/measure/hidden-desktop.ps1`,
`start-vmix.ps1` and `stop-vmix.ps1` in the interposer's repository).

Two things are called desktops. A **virtual desktop** is what Task View
shows, and only arranges windows. A **desktop object** is a Win32 object that
holds windows, menus and hooks, made with `CreateDesktopW`. They aren't the
same thing, as Microsoft's Windows SDK team answered under its post cited
below. This skill uses a desktop object.

## When

- **Use it** for any GUI program you start that Parker doesn't need to see,
  driven through something other than its window: an API (vMix's HTTP API),
  its files, its outputs (a recording, a stream, a virtual device).
- **Not for** a program Parker asked to see, or one whose window is what
  you're testing. Capturing a window there, UI Automation and elevated
  programs weren't tried (below).

## Release everything, whatever happens

A program left running there is one Parker can't see. It still holds its
ports, files and devices, and his own programs then fail in ways he can't
trace: a second vMix can't take port 8088 while a hidden one holds it.

- **Every way out of a start releases what it took:** success, a failure at
  any step, and an interruption. Write the start as `try` and `finally`, with
  a flag set only once the program is up, and clean up in `finally` when the
  flag isn't set. In PowerShell, an interruption (Ctrl+C, or a stopped
  pipeline) skips `catch` but runs `finally`.
- **What to release:**
  - the program, and every process it started;
  - the desktop handle, with `CloseDesktop`: `CloseHandle` fails on one with
    `ERROR_INVALID_HANDLE` and leaves the desktop open (tested on Windows 11,
    build 26300);
  - every file you backed up for it, put back (It still runs as Parker,
    below).
- **Check that it's gone by the desktop, not by the process list.** The
  desktop exists only while a handle to it is open or a thread runs on it,
  so once `OpenDesktopW` fails for its name, nothing is left. A process list
  isn't proof: an exited process stays listed while any handle to it is
  open, as a script's own `Get-Process` result keeps it.
- **If the desktop outlives the stop,** list its windows (While it runs,
  below), stop the processes that own them, and check again. If it's still
  there, fail, and name what's left.
- **Before your turn ends,** stop everything you started there, and check
  that each desktop you made is gone. Leave nothing running between turns:
  Parker works on the machine in between.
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
- So Parker would have to move the window by hand at every start. Tools that
  drive the undocumented `IVirtualDesktopManagerInternal` change with each
  Windows build: don't use them.

## How

1. **Make a desktop** in the interactive window station, `WinSta0`, with
   `CreateDesktopW` and `GENERIC_ALL`. If one of that name exists, it
   returns that one (Microsoft's page for `CreateDesktopW`). Name it after
   the task, so that two tasks never share one.
2. **Start the program on it** with `CreateProcessW`, its
   `STARTUPINFO.lpDesktop` set to `WinSta0\<name>`.
3. **Hold the desktop handle until the program has attached to it,** then
   close it. `CreateProcessW` returns before the program's first thread
   reaches the desktop, and a desktop closed before then is destroyed: the
   program exits as it starts (`winver.exe` did). `WaitForInputIdle` waits
   until a GUI program waits for input, by which time it has attached. It
   returns at once for a console program (Microsoft's page for it), so this
   covers GUI programs only.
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

    // Makes the desktop, or opens it if it exists, starts the command on it,
    // and returns the process's ID. Closes the desktop handle on every path.
    public static int Start(string desktop, string application, string commandLine, string directory) {
        IntPtr handle = CreateDesktopW(desktop, IntPtr.Zero, IntPtr.Zero, 0, GENERIC_ALL, IntPtr.Zero);
        if (handle == IntPtr.Zero) throw new Win32Exception(Marshal.GetLastWin32Error(), "CreateDesktopW");
        try {
            var startup = new STARTUPINFO();
            startup.cb = Marshal.SizeOf(typeof(STARTUPINFO));
            startup.lpDesktop = @"WinSta0\" + desktop;
            PROCESS_INFORMATION information;
            if (!CreateProcessW(application, new StringBuilder(commandLine), IntPtr.Zero, IntPtr.Zero,
                    false, 0, IntPtr.Zero, directory, ref startup, out information))
                throw new Win32Exception(Marshal.GetLastWin32Error(), "CreateProcessW");
            CloseHandle(information.hThread);
            // This handle keeps the desktop alive until the program's thread
            // has attached to it.
            WaitForInputIdle(information.hProcess, 30000);
            CloseHandle(information.hProcess);
            return information.dwProcessId;
        } finally {
            CloseDesktop(handle);
        }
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
    # Back up the files the program writes here (It still runs as Parker).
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

- **Never call `SwitchDesktop`.** It would make that desktop the one
  Parker's screen and keyboard are on, with no taskbar and nothing to switch
  back.
- **Nothing can answer a dialog there,** and a program blocked on one may
  still look alive through its API. When it stops responding as expected,
  list the desktop's visible windows (`Windows` above). Both vMix's and
  `winver.exe`'s desktops held, beside the program's own window, two of its
  windows of the classes `UAC_InputIndicatorOverlayWnd` and
  `UAC Input Indicator`. Those are Windows' text input indicator, not
  consent prompts.
- **See what it shows through the program itself,** where it can export
  it: vMix's API wrote PNGs of what it rendered (`SnapshotInput`,
  `Snapshot`).

## It still runs as Parker

- **The program reads and writes Parker's own profile:** its settings,
  recent files and autosaves. vMix 30 rewrote its `user.config` seconds
  after starting, and its `%APPDATA%\last.vmix` while it ran, which replaced
  Parker's last preset with a test's (2026-12-09). Out of sight, nothing
  showed it happening.
- **Before starting it, back up every file it writes; after stopping it,
  put them back.** Find them by comparing timestamps and hashes before and
  after a short run. Keep each backup beside its file, durably, not in a
  temporary folder that a reboot clears.
- **Where the program can run on settings of its own,** a portable mode or
  a flag naming its settings folder, use that instead.
- **One instance at a time:** check that Parker's own copy isn't running
  before starting one (vMix holds port 8088), and stop only what you
  started.

## Tried, and not

- **Tried** on Windows 11 Pro, build 26300 (2026-12-09), with vMix
  30.0.0.38 and `winver.exe`. Neither showed a window on Parker's screen.
  vMix's HTTP API answered, it decoded SRT streams and rendered them. A
  start that failed at its deadline stopped vMix, put its files back with
  the same hashes, and left no desktop. A start of a program that doesn't
  exist left no desktop either.
- **Not tried:** console programs, packaged (MSIX or Store) apps, elevated
  programs, Windows Graphics Capture, DWM capture or UI Automation of a
  window on that desktop, `SendInput` to it, and a screenshot of the whole
  desktop.

## Sources

- Microsoft Learn: [`CreateDesktopW`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-createdesktopw),
  [`CloseDesktop`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-closedesktop),
  [`WaitForInputIdle`](https://learn.microsoft.com/windows/win32/api/winuser/nf-winuser-waitforinputidle),
  [`IVirtualDesktopManager::MoveWindowToDesktop`](https://learn.microsoft.com/windows/win32/api/shobjidl_core/nf-shobjidl_core-ivirtualdesktopmanager-movewindowtodesktop).
- Windows SDK team, [Virtual Desktop Switching in Windows 10](https://learn.microsoft.com/archive/blogs/winsdk/virtual-desktop-switching-in-windows-10)
  (2015, archived on Microsoft Learn), and its comments on desktop objects.
- Raymond Chen, [Virtual desktops are an end-user window management feature, not a programmatic one](https://devblogs.microsoft.com/oldnewthing/20201123-00/?p=104476)
  (The Old New Thing, 2020-11-23).
