# elderberry-python1

Sonatype sample app — **Python 3.12 / Django** dependency explorer.

Part of a 10-app set for testing Sonatype Lifecycle scanning, golden versions, continuous monitoring, and automated remediation.

## Quick Start

```bash
make up
# → http://localhost:8086
```

## What This App Does

A web UI for browsing this app's direct dependencies. Search by name or version, click through to a detail page with a link to Sonatype's OSS Index for component research.

## Dependencies

This app ships with **22 direct dependencies** intentionally chosen to produce interesting Sonatype Lifecycle scan results. Some are shared with `fig-python2` (the paired Python/FastAPI app) at different versions to exercise cross-app upgrade recommendations.

## Commands

| Command | What it does |
|---------|-------------|
| `make up` | Build and start via Docker |
| `make down` | Stop |
| `make test` | Run tests in Docker |
| `make scan` | Sonatype CLI scan (requires IQ_SERVER_URL, IQ_USERNAME, IQ_TOKEN) |
| `make logs` | Tail container logs |
| `make build` | Build production Docker image |

## Endpoints

| Path | Description |
|------|-------------|
| `/` | Homepage — search bar + dependency grid |
| `/dep/{name}/{version}` | Dependency detail page with Sonatype research link |
| `/info` | JSON: app name, framework, ecosystem, dep count |
| `/health` | Health check |
| `/api/search?q=term` | JSON search API for dependencies |

## Paired With

**fig-python2** (FastAPI) — shares requests, pyyaml, pillow, urllib3, certifi at different versions plus markdown, python-dateutil, click at the same version.
