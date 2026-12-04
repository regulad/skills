# Web development

## Browsers

- **The browsers in scope** are the current releases of Safari, Chrome, and
  Firefox, and no others, unless the project's scope says otherwise.
- **MDN's Baseline is the support floor.** A feature that is Baseline widely
  available is used freely. The build states the floor as the `browserslist`
  query `baseline widely available`, never as a hand-kept list of browser
  versions, and no page checks a visitor's browser by its User-Agent.
- **Above the floor, enhance progressively.** A newer feature is detected at
  runtime (`"name" in object`, `CSS.supports()`, `@supports`, a media
  query), and the page still works without it: a layout that falls back to
  a plainer one, a transition that falls back to a plain navigation.
- **Fill gaps with a polyfill that defers to the browser.** Where the
  project needs something the floor lacks, use a polyfill that installs only
  when the native implementation is missing, as `es-shims`'s `shim()` does,
  rather than a workaround of your own. Where none exists and one would make
  sense, write one that way, in a shared repository if several projects
  would use it.

## The visitor's settings

- **The color scheme follows `prefers-color-scheme`, and nothing else.** The
  site has no toggle of its own, and no library for one, such as
  `next-themes`. It sets `color-scheme` so that form controls and scroll bars
  follow too.
- **`prefers-reduced-motion` turns motion off.**
- **A site that only serves information works without script.** A landing
  page, a blog, or documentation renders its content and its navigation with
  JavaScript off, and its scripts only enhance it. On any site, anything
  hidden until a script runs is hidden only under
  `@media (scripting: enabled)`.

## Deterministic rendering

The site looks and behaves the same in every browser in scope, as far as
the platform allows. Leave nothing to a browser's or an OS's defaults where
they differ:

- **Fonts:** the site serves every face it uses, in Next.js through
  `next/font`. A `font-family` fallback only covers the moment before the
  site's own face loads.
- **Styles:** a reset, such as Tailwind's Preflight, under everything, and
  buttons and inputs styled explicitly rather than left to the platform.
- **Layout:** images and media get explicit sizes or the `aspect-ratio`
  property, and scrolling containers `scrollbar-gutter: stable`, so nothing
  shifts as they load or overflow.
- **Motion:** animations are timed by the clock, not by frames, so displays
  of different refresh rates show the same thing.
- **Testing:** a change is checked in all three engines (WebKit, Blink,
  and Gecko), for example with Playwright's three browsers.

## Performance

- **The main thread stays free.** Work that can't finish well inside a frame
  runs in a worker, or is split across frames.
- **Sentry's browser SDK sends through the site's own route** (its `tunnel`
  option), so ad blockers don't drop events. What it sends is limited as
  User privacy in telemetry says.
