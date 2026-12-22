# Skill: CI/CD Troubleshooting

## Purpose
Diagnose and unblock failed CI/CD pipeline runs (build, test, deploy stages).

## Workflow
1. **Locate the failing stage** — identify which job failed (lint, build, test, deploy) and whether it is a new failure or a persistent one.
2. **Read the raw logs** — scroll to the *first* error, not the last. Later failures are usually cascades.
3. **Classify the failure**
   - **Infra/transient**: network timeouts, runner disconnection, rate limits → retry once.
   - **Code/test**: failing tests, lint errors, type errors → route to the commit author.
   - **Config**: missing secret, bad YAML, wrong environment variable → fix pipeline definition.
   - **Dependency**: broken package version, lockfile drift, registry outage → pin or upgrade.
4. **Check recent changes** — diff the pipeline file and dependency files against the last green run; correlate failure start with a specific commit.
5. **Remediate and verify** — apply the smallest fix, re-run only the failed job when possible, and confirm the pipeline goes green.

## Common patterns
| Failure signature | Likely cause | Fix |
|---|---|---|
| `401 unauthorized` on registry | Expired/missing credential | Rotate secret, re-check scope |
| `ModuleNotFoundError` in CI only | Environment/lockfile drift | Regenerate lockfile, verify install step |
| Flaky test, passes on retry | Race condition or shared state | Quarantine + ticket, do not ignore |
| Deploy step fails post-build | Environment config or approval gate | Check env vars, secrets, manual approvals |
| Runner out of disk/memory | Artifact bloat | Clean cache, raise runner size |

## Rules
- Never force-merge to skip a red pipeline; document any approved exception.
- A retried-and-passing run still needs the root cause noted.
