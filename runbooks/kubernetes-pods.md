# Runbook: Kubernetes Pod Issues

## Applies to
Pods that are Pending, CrashLoopBackOff, ImagePullBackOff, OOMKilled, or not Ready.

## Prerequisites
- `kubectl` configured for the target cluster with read access.
- Familiarity with the Kubernetes troubleshooting skill.

## Procedure

### 1. Triage
```
kubectl get pods -n <namespace>
kubectl get events -n <namespace> --sort-by=.lastTimestamp | tail -20
```
Identify the failing pods and recent events.

### 2. Diagnose by symptom

**ImagePullBackOff**
```
kubectl describe pod <pod> -n <ns> | grep -A5 Events
```
Fix: wrong image tag, missing registry secret (`imagePullSecrets`), registry rate limit.

**CrashLoopBackOff**
```
kubectl logs <pod> -n <ns> --previous
```
Fix: application error on startup, missing env/config, or container exceeding limits.

**Pending**
```
kubectl describe pod <pod> -n <ns> | grep -A10 Events
```
Fix: insufficient CPU/memory on nodes, unsatisfiable nodeSelector/taints, missing PVC.

**OOMKilled**
```
kubectl describe pod <pod> -n <ns> | grep -i "last state"
```
Fix: raise memory limits in the deployment, or find the memory leak.

**Running but not Ready**
Check readiness probe path/port and whether the app needs warm-up time.

### 3. Verify service wiring
```
kubectl get endpoints <svc> -n <ns>
```
Empty endpoints means the service selector does not match pod labels.

### 4. Remediate
- Rollback a bad deploy: `kubectl rollout undo deployment/<name> -n <ns>`
- Apply fixed manifest: `kubectl apply -f <file>`
- Watch recovery: `kubectl rollout status deployment/<name> -n <ns>`

### 5. Escalate
Escalate to the service owner if logs point to application code, or to the platform team for node capacity and networking issues.
