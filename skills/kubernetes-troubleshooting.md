# Skill: Kubernetes Troubleshooting

## Purpose
Diagnose pod, node, and service issues in Kubernetes clusters following a systematic triage flow.

## Workflow
1. **Triage the workload**
   - `kubectl get pods -n <ns>` — note STATUS (`Pending`, `CrashLoopBackOff`, `ImagePullBackOff`, `OOMKilled`, `Running` but not Ready).
2. **Describe the failing pod** — `kubectl describe pod <pod> -n <ns>`; read the Events section at the bottom first (scheduling failures, probe failures, image errors).
3. **Read logs**
   - Current: `kubectl logs <pod> -n <ns> --previous` (previous container on crash loops).
   - If the pod is missing: check the controller (`kubectl get deploy,rs,job -n <ns>`).
4. **Check resources**
   - Pending pod → `kubectl describe pod` for `Insufficient cpu/memory` and node conditions.
   - OOMKilled → compare container memory limit vs actual usage.
5. **Verify connectivity** — `kubectl get svc,endpoints -n <ns>`; confirm endpoints exist and service selector matches pod labels.
6. **Remediate** — apply the minimal change: bump resource limits, fix image tag, correct probes, roll back `kubectl rollout undo deployment/<name>`.

## Fast diagnosis table
| Symptom | First command | Usual fix |
|---|---|---|
| `ImagePullBackOff` | describe pod → events | Fix image tag / registry secret |
| `CrashLoopBackOff` | `logs --previous` | Fix app error, raise limits |
| `Pending` | describe pod → events | Add capacity or adjust requests |
| Not Ready (readiness probe) | describe pod → probe config | Fix probe path/port or app startup time |
| Service has no endpoints | `get endpoints` | Fix label selector mismatch |

## Guardrails
- Never delete pods to "fix" a crash loop without understanding the crash first.
- Prefer `rollout undo` over editing live manifests during incidents.
- Record every change made to the cluster in the incident timeline.
