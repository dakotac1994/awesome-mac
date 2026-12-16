#!/usr/bin/env python3
"""Validate data/apps.json for awesome-mac.

Run locally before opening a PR, and in CI:

    python3 scripts/validate_data.py
"""
import json
import os
import re
import sys
from datetime import date
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "apps.json")

REQUIRED = {"name", "description", "category", "homepage",
            "license", "pricing", "native", "verified", "verified_on"}
ALLOWED = REQUIRED | {"repo"}
CATEGORIES = {"productivity", "developer-tools", "utilities-menu-bar",
              "window-management", "media-design", "security-privacy",
              "ai-powered", "file-management", "terminal-shell",
              "system-performance", "note-taking-writing"}
PRICING = {"Open source", "Free", "Freemium", "Paid (one-time)", "Subscription"}
# Query parameters that mark referral / campaign tracking links.
TRACKING_PARAMS = re.compile(
    r"^(utm_.*|ref|ref_src|referrer|source|src|via|aff|affiliate|"
    r"campaign|fbclid|gclid|mc_cid|mc_eid)$", re.I)


def tracking_params(url):
    return [k for k in parse_qs(urlparse(url).query) if TRACKING_PARAMS.match(k)]


def main():
    errors = []
    raw = open(PATH, encoding="utf-8").read()
    if not raw.endswith("\n"):
        errors.append("data/apps.json must end with a newline")
    data = json.loads(raw)
    if not isinstance(data, list) or not data:
        print("data/apps.json must be a non-empty list")
        return 1

    for i, e in enumerate(data):
        tag = f"entry {i} ({e.get('name')})"
        missing = REQUIRED - e.keys()
        if missing:
            errors.append(f"{tag}: missing {sorted(missing)}")
            continue
        extra = e.keys() - ALLOWED
        if extra:
            errors.append(f"{tag}: unknown fields {sorted(extra)}")
        if e["category"] not in CATEGORIES:
            errors.append(f"{tag}: bad category {e['category']!r}")
        if e["pricing"] not in PRICING:
            errors.append(f"{tag}: bad pricing {e['pricing']!r}")
        if not isinstance(e["native"], bool):
            errors.append(f"{tag}: native must be true/false")
        if not isinstance(e["verified"], bool):
            errors.append(f"{tag}: verified must be true/false")
        if not isinstance(e["homepage"], str) or not e["homepage"].startswith("https://"):
            errors.append(f"{tag}: homepage must be an https:// URL")
        try:
            date.fromisoformat(e["verified_on"])
        except (TypeError, ValueError):
            errors.append(f"{tag}: verified_on must be an ISO date (YYYY-MM-DD)")

        if "repo" in e and (not isinstance(e["repo"], str)
                            or not e["repo"].startswith("https://github.com/")):
            errors.append(f"{tag}: repo must be a https://github.com/ URL "
                          "(omit the field for closed-source apps; never null)")

        # License / pricing consistency.
        is_oss = e["license"] != "Commercial"
        if is_oss:
            if e["pricing"] != "Open source":
                errors.append(f"{tag}: open-source license {e['license']} requires "
                              f"pricing \"Open source\" (got {e['pricing']!r}); "
                              "mention paid tiers in the description")
            if "repo" not in e:
                errors.append(f"{tag}: open-source license {e['license']} requires a repo field")
        else:
            if e["pricing"] == "Open source":
                errors.append(f"{tag}: pricing \"Open source\" requires an open-source license")
            if "repo" in e:
                errors.append(f"{tag}: Commercial entries must not have a repo field")

        for field in ("homepage", "repo"):
            if isinstance(e.get(field), str):
                bad = tracking_params(e[field])
                if bad:
                    errors.append(f"{tag}: {field} has tracking parameters {bad}; use a clean URL")

    names = [e.get("name") for e in data]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        errors.append(f"duplicate names: {dupes}")

    if errors:
        print(f"data/apps.json: {len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: data/apps.json: {len(data)} entries validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
