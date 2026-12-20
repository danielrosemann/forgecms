# Telemetry (opt-in, default off)

Same schema as the infra-pilot / ai-chat-webui / ed-docs SDKs:
`{app, version, event, props, ts}`, batched as `{"events": [...]}`.

- **Default off.** Nothing is queued or sent unless `TELEMETRY_OPT_IN=1`
  (and `TELEMETRY_ENDPOINT` is set for `flush()`).
- **Never collected:** post content, titles, slugs, usernames, emails, IPs,
  hostnames, paths, secrets. Forbidden keys are filtered in code
  (`_clean`), string values are capped at 40 chars, no spaces.
- **Allowed shape:** counters and buckets only, e.g. `post_published`
  with `size_bucket`.
- **No producers yet.** This step adds the SDK only; connecting events and
  a collector endpoint is a separate, explicit decision.
- Telemetry failures are swallowed: `flush()` returns 0 and never raises
  into CMS code.
