# Runbook: CI/CD Pipeline Failures

## Applies to
Failed builds, failing tests, and blocked deployments in the CI/CD pipeline.

## Prerequisites
- Access to pipeline logs for the failing run.
- Knowledge of the CI/CD troubleshooting skill.

## Procedure

### 1. Identify the failure
- Which job failed: lint, build, test, or deploy?
- Is this the first failure or has it been failing across runs/branches?
- Did a deploy, dependency update, or pipeline change land just before it broke?

### 2. Read the logs correctly
- Scroll to the **first** error. Everything after is usually a cascade.
- For test failures, capture the failing test name and the assertion output.

### 3. Triage by category

**Infra / transient** (network timeouts, runner lost, rate limits)
→ Retry once. If it fails again, treat as persistent and dig deeper.

**Code / test failure**
→ Assign to the commit author. Do not retry; do not skip.

**Pipeline config** (missing secret, bad YAML, wrong env var)
→ Fix the pipeline definition. Verify the secret exists in the correct environment scope.

**Dependency failure** (new package version broke build, registry outage)
→ Pin the last known-good version, open a follow-up to upgrade deliberately.

### 4. Deploy-stage failures
- Check environment approvals and manual gates first.
- Verify target environment health (is the cluster/instance reachable?).
- If the deploy partially applied, roll back before retrying to avoid a half-migrated state.

### 5. Verify and close
- Re-run the failed job, confirm the pipeline is green.
- Record the root cause and the fix in the incident/ticket system.

## Guardrails
- Never merge with a red pipeline without a documented, approved exception.
- A run that passes on retry still gets a root-cause note.
