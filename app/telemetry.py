"""Opt-in telemetry, same schema as infra-pilot / ai-chat-webui / ed-docs.

Default off: nothing is queued or sent unless TELEMETRY_OPT_IN=1.
Never sends post content/titles/slugs, usernames, emails, IPs or paths;
forbidden keys are filtered technically, not just by convention.
No producers are wired yet - that is a separate, explicit follow-up.
"""
import json
import os
import time
import urllib.request

FORBIDDEN = (
    "password", "api_key", "token", "secret", "prompt", "content",
    "title", "slug", "ip", "hostname", "username", "email", "path", "url",
)


def _clean(props):
    out = {}
    for key, value in (props or {}).items():
        if any(bad in key.lower() for bad in FORBIDDEN):
            continue
        if isinstance(value, (int, float, bool)):
            out[key] = value
        elif isinstance(value, str) and len(value) <= 40 and " " not in value:
            out[key] = value
    return out


class Telemetry:
    def __init__(self, app="forgecms", version="0", endpoint=None, opt_in=None):
        self.app = app
        self.version = version
        self.endpoint = endpoint or os.environ.get("TELEMETRY_ENDPOINT")
        self.opt_in = (os.environ.get("TELEMETRY_OPT_IN") == "1") if opt_in is None else bool(opt_in)
        self.queue = []

    def event(self, name, props=None):
        if not self.opt_in:
            return False
        self.queue.append({
            "app": self.app,
            "version": self.version,
            "event": str(name)[:60],
            "props": _clean(props),
            "ts": int(time.time()),
        })
        return True

    def post_published(self, size_bucket):
        """ForgeCMS specifics: size bucket only, never title/slug/content."""
        return self.event("post_published", {"size_bucket": size_bucket})

    def flush(self):
        if not self.opt_in or not self.endpoint or not self.queue:
            return 0
        events, self.queue = self.queue, []
        try:
            req = urllib.request.Request(
                self.endpoint,
                data=json.dumps({"events": events}).encode(),
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=5) as res:
                return len(events) if 200 <= res.status < 300 else 0
        except Exception:
            return 0  # telemetry must never break the CMS
