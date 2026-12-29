# Contributing

Thanks for helping keep this the most current directory of great macOS apps!

## Adding an entry

1. **Check it fits:** the entry must be a real, installable macOS app or tool (not a web-only service, not a Windows-only port, not an iOS-only app). This list covers all license types — open-source, free, freemium, paid, and subscription apps all belong here. Discontinued apps, malware-flagged tools, and pure web services don't count. A PR must point at a primary source: the vendor's official site or the project's official repo.
2. **Edit `data/apps.json` only.** `README.md` is generated from the data file by `generate_readme.py`; never edit README.md by hand. After your PR merges, a workflow on `main` regenerates README.md (tables and totals) from the data file, so you don't need to regenerate it or rebase to update counts. Categories are described in `docs/categories.md`. "Native" means built on macOS frameworks (AppKit/SwiftUI/Catalyst); Electron and web-wrapper apps are not native.
   Tag verification honestly: every entry in this list is checked against its official source; if you couldn't verify a fact, say so rather than softening it.
3. **One app per PR.** Submitting several apps (even from the same vendor)? Open one PR for each so each can be reviewed on its own.
4. **Add a record** to `data/apps.json` with these exact fields:

| field | type | values |
|---|---|---|
| `name` | string | app / tool name |
| `description` | string | one or two short sentences on what the app does (not a price list or tagline) |
| `category` | string | `productivity` / `developer-tools` / `utilities-menu-bar` / `window-management` / `media-design` / `security-privacy` / `ai-powered` / `file-management` / `terminal-shell` / `system-performance` / `note-taking-writing` |
| `homepage` | string | official https:// URL, with no tracking or referral parameters |
| `repo` | string | public `https://github.com/` repo URL; required for open-source apps, omitted (not `null`) otherwise |
| `license` | string | exact OSS license id (e.g. `MIT`), or `Commercial` |
| `pricing` | string | `Open source` / `Free` / `Freemium` / `Paid (one-time)` / `Subscription`. Any open-source license ⇒ `Open source` (mention paid tiers or hosted plans in the description); `Open source` is only for open-source licenses |
| `native` | bool | `true` if built on native macOS frameworks |
| `verified` | bool | `true` only if you confirmed the entry on an official source |
| `verified_on` | string | ISO date you checked the official source, e.g. `2026-12-15`; the README intro is generated from these dates |

5. **Validate:** run `python3 scripts/validate_data.py` and commit only `data/apps.json`. Insert your record next to apps of the same category in alphabetical order (not at the end of the file), so parallel PRs don't collide. You can run `python3 generate_readme.py` locally to preview, but don't commit README.md.

## Disclosure and links

- **Disclose any connection to the app.** If you made it, work for or with its maker, or were asked or paid to submit it, say so in the PR description. Maker submissions are welcome; undisclosed ones may be closed.
- **No tracking parameters.** Homepage and repo URLs must be clean: no `utm_*`, `ref=`, `source=`, affiliate or referral codes. CI rejects them.

## Verification standard

- Homepage links must resolve to the vendor's real site or the Mac App Store page.
- Pricing and license claims come from the official pricing page, App Store listing, or repo license file — never inferred.
- Entries that can't be verified on an official source carry `verified: false`.
- Notable exclusions (checked but rejected) go in `docs/excluded-and-retired.md` with a reason.

## Link checks

PR CI checks only the links your PR adds or changes with [lychee](https://github.com/lycheeverse/lychee); those must resolve. Dead links already in the list don't block your PR: a weekly scan keeps them in a single "Dead links report" issue for maintainers.
