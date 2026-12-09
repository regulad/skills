# Toolchains and frameworks

These choices are for what you start: a new project, or a new part of one.
A fork, a patch or an existing project keeps the build tool and the UI
framework it already has, as its upstream does.

## Build tools

- **CMake** for most native projects, such as those in C or C++.
- **Cargo** for Rust. Where Rust is one part of a larger CMake build, CMake
  builds it through Corrosion (`corrosion-rs/corrosion`), which runs Cargo
  and imports its crates as CMake targets, as regulad/ChronoTV builds its
  OBS plugin.
- **Gradle** for the JVM's languages: Java, Kotlin and the rest.
- **Poetry** for Python.
- **pnpm** for JavaScript and TypeScript.
- **Any other language's canonical build tool,** where it has one, such as
  Go's `go` command, Zig's `zig build` and .NET's `dotnet`.

## UI frameworks

Use the platform's native widgets where possible, but don't lock a project
into one language, or into tooling that isn't available everywhere it needs
to be.

- **Windows:** WinUI 3, for a new app.
- **macOS:** SwiftUI, for a native app. SwiftUI also serves a small iOS app.
- **Android:** Jetpack Compose.
- **Cross-platform, on mobile or the desktop:** React Native, with
  Microsoft's `react-native-windows` and `react-native-macos` on the
  desktop. Never Electron, which ships a copy of Chromium in every app and
  draws HTML in place of the platform's widgets.
- **Avoid Flutter where possible:** it draws its own widgets rather than the
  platform's, and ties the app to Dart.

## Bindings

- **Before calling an API from another language, look for a binding that
  already exists,** above all for a native API. For example:
  - PyNaCl, which binds libsodium (NaCl's portable fork), in Python;
  - Microsoft's `windows` crate, for Win32 and WinRT in Rust;
  - Microsoft's `windows-reactor` crate, for WinUI 3 in Rust, a preview
    whose API may still change.
- **Judge a binding as any other library:** maintained, under a license the
  project can take, and the API vendor's own or the ecosystem's established
  one where there is a choice.
- **Generate a binding yourself** (Rust's `bindgen`, Go's `cgo`) only where
  no maintained one covers what the project calls, and record in the
  project's docs which ones you checked and why each fell short.
