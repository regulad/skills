# User privacy in telemetry

Error reporting and analytics (Sentry, or anything like it) carry nothing
that identifies a person.

- **No PII:** no names, email addresses, usernames, device names, or the
  contents of messages and files. Leave the SDK's default-PII switch off:
  Sentry's `sendDefaultPii`. Sentry's JavaScript SDK is replacing it with
  `dataCollection`, and passing that option at all makes its categories
  permissive by default, so set `userInfo: false` and each of the others.
- **No IP address is stored.** Turn on the setting that prevents storing IP
  addresses in the Sentry project's Security & Privacy settings, and ask for
  it in the homelab hand-off along with the project. The app never sets one
  itself (no `ip_address` in Sentry's `setUser`), and deny lists keep
  headers such as `X-Forwarded-For` out of events.
- **Approximate location is the one carve-out:** the country, region, or
  city the service derives from the connection is fine, as long as the
  address itself isn't kept.
- **Identify a user or device by one opaque ID at most, made fresh at each
  start:** a random ID generated when the app starts, or a trace ID.
  Nothing that persists across launches: no per-install ID, and never an
  email address (hashed or not), a username or a hardware serial. Where an
  SDK persists an ID of its own, override it. `sentry-native` stores an
  installation ID and sends it as `user.id`, and as the session's ID,
  whenever the app sets none, so set a per-start ID with
  `sentry_set_user()`.
- Where an existing project sends more than this, tell the operator and propose
  the fix.
