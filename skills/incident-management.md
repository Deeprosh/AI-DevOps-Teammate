# Skill: Incident Management

## Purpose
Coordinate detection, mitigation, and communication for production incidents.

## Severity levels
- **SEV1**: Full outage or data loss. All hands, status page update within 15 minutes.
- **SEV2**: Major degradation, significant user impact. Immediate response, update every 30 minutes.
- **SEV3**: Minor/degraded feature, workaround exists. Handle during business hours.

## Incident workflow
1. **Declare** — create the incident channel/ticket with a one-line summary: what is broken, since when, who is affected.
2. **Mitigate before diagnosing** — choose the fastest safe mitigation (rollback, failover, feature-flag off, scale up). Do not debug in production while users are down.
3. **Communicate** — post updates at a fixed cadence (15–30 min for SEV1/2) even when there is no news: "still investigating, next update at HH:MM".
4. **Investigate** — once mitigated, trace root cause with logs, metrics, recent deploys, and the AWS/Kubernetes troubleshooting skills.
5. **Resolve** — confirm mitigation works, close the incident, and schedule the postmortem.

## Postmortem (blameless)
Required sections:
- Timeline (detect → declare → mitigate → resolve)
- Root cause (technical, not personal)
- Impact (users, revenue, SLA)
- What went well / what went poorly
- Action items with owners and due dates

## Guardrails
- Never blame individuals; assume good people, bad systems.
- One incident commander at a time; they coordinate, they do not fix.
- All commands run during an incident must be logged in the timeline.
