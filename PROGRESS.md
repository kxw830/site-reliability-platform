# SRE Reliability Platform — Progress

## Project Roadmap

- [x] Phase 0 — Environment setup
- [ ] Phase 1 — Application development
- [ ] Phase 2 — Networking, CDN and load balancing
- [ ] Phase 3 — Docker and Docker Compose
- [ ] Phase 4 — GitHub Actions and CI/CD
- [ ] Phase 5 — Kubernetes and Helm
- [ ] Phase 6 — Terraform and AWS
- [ ] Phase 7 — Prometheus and Alertmanager
- [ ] Phase 8 — Grafana
- [ ] Phase 9 — Loki and Grafana Alloy
- [ ] Phase 10 — Splunk
- [ ] Phase 11 — OpenTelemetry and distributed tracing
- [ ] Phase 12 — SRE practices and incident response
- [ ] Phase 13 — Portfolio documentation

## Completed Incidents

### INC-001 — Ubuntu Desktop Failure

- Suspected cause: VirtualBox graphics driver compatibility.
- Resolution: Changed VMSVGA to VBoxSVGA.
- Status: Resolved.

### INC-002 — SSH Private Key Passphrase

- Cause: Unable to decrypt the original private key.
- Resolution: Generated and registered a replacement SSH key.
- Status: Resolved.
- Follow-up: Verify obsolete GitHub SSH key was revoked.

### INC-003 — GitHub Repository Not Found

- Investigated SSH authentication, remote URLs, repository names, and authorization.
- Successfully pushed the repository.
- Exact final root cause was not documented.
- Status: Resolved.

### INC-004 — TLS Certificate Not Yet Valid

- Encountered while installing Claude Code.
- Suspected cause: Stale VM system clock after restoring a saved VirtualBox state.
- Investigated system time, NTP, RTC, and systemd-timesyncd.
- Status: Final resolution needs verification.

## Current Checkpoint

Phase 1 — Application development (in progress). Last updated: 2026-12-29.

Completed:

- Step 1.1: Installed python3-venv and created `.venv` (Python 3.12.3, pip 24.0).
- Step 1.2: Installed FastAPI 0.170.4 and Uvicorn 0.58.0 in `.venv`. `pip check` found no broken requirements.
- Step 1.3: Pinned 20 packages in `requirements.txt` with `pip freeze`. Reviewed transitive dependencies and their security risk.
- Step 1.4: Wrote `main.py` by hand with a `GET /health` endpoint, served by Uvicorn on 127.0.0.1:8000. `curl` returned 200 OK.
- Step 1.5: Compared two controlled failures (see below).
- Step 1.6: Committed the working API locally (`2ae5f3e`).

Mistakes and lessons:

- Typed `FASTAPI` instead of `FastAPI`, causing a `NameError`. Python is case-sensitive. `py_compile` checks only syntax, so it passed; `python3 -c "import main"` exposed the bug.

Controlled failures:

- Unknown path (`/healthz`): 404 Not Found. The server is up, but no route matched. Suspect a wrong URL, a missing route, or proxy misrouting. A crash while handling a request normally gives 500.
- Uvicorn stopped: no HTTP status code, because no server was running to send one.
- Connection refused (curl exit code 7): the host answered, but nothing is listening on the port. Check the process, port, and bind address.
- Timeout (curl exit code 28): nothing answered. Check the firewall, network route, and host.

Next: Step 1.7 — Commit `PROGRESS.md` and the `.gitignore` change, then continue building the API.

To resume, in the command terminal:

```bash
cd ~/projects/site-reliability-platform
source .venv/bin/activate
```

In the Claude Code terminal, run `claude --continue` from the same directory.

Continue one step at a time.
