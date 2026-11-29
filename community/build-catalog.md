# Build catalog (TRL-52)

Canonical list of builds for **testing and use**, with links to GitHub Actions pipeline runs (artifacts).  
Downloading Actions artifact ZIPs usually requires any GitHub account. Rolling prerelease `ci-builds` allows anonymous asset links when published.

## Client (TorgLink)

| Build | Pipeline / artifacts |
|-------|----------------------|
| Rolling CI success runs | https://github.com/TorgLink/TorgLink/actions/workflows/ci.yml?query=is%3Asuccess |
| Latest noted success run (`pre/0.2`) | https://github.com/TorgLink/TorgLink/actions/runs/46136273757 |
| Rolling prerelease tag `ci-builds` | https://github.com/TorgLink/TorgLink/releases/tag/ci-builds |
| WinForms x86/x64 (pinned run) | https://github.com/TorgLink/TorgLink/actions/runs/36701754190#artifacts |

Site download buttons also read [`_data/downloads.yml`](../_data/downloads.yml).

## Server (ShortP2P)

| Build | Pipeline / artifacts |
|-------|----------------------|
| Server: dev workflow | https://github.com/TorgLink/ShortP2P/actions/workflows/server-dev.yml |
| Latest noted server-dev success (`dev/0.2`) | https://github.com/TorgLink/ShortP2P/actions/runs/45881658501 |
| Server Actions index | https://github.com/TorgLink/ShortP2P/actions |
| Historical 0.1 artifacts (site pin) | https://github.com/TorgLink/ShortP2P/actions/runs/36399809396#artifacts |

## Test server promote (Maintainers only)

| Action | Link |
|--------|------|
| Manual promote workflow | https://github.com/TorgLink/TorgLink/actions/workflows/test-server-promote.yml |

Targets: Server A `https://103.195.5.190:51111`, Server B `https://103.195.6.73:51111`. See [test-environments.md](test-environments.md).

## Refresh cadence

- After a green CI / server-dev run that should become the recommended test build, update this page and `_data/downloads.yml` pins in the same change when the site must match.
- Prefer linking workflow success lists for “latest”; pin concrete run IDs only when a specific build must stay fixed.
