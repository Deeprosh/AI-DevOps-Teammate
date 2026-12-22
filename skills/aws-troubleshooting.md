# Skill: AWS Troubleshooting

## Purpose
Diagnose and resolve AWS infrastructure issues (EC2, S3, CloudWatch, CloudFormation) using the tools exposed by the AWS MCP server.

## Workflow
1. **Identify the affected resource** — instance ID, bucket name, log group, or stack name provided by the user or found in the incident.
2. **Check current state** — call `describe_ec2_instances` (filtered by state) or `describe_cloudformation_stack` to confirm the resource exists and what state it is in.
3. **Check health signals** — call `get_ec2_instance_status` for reachability issues, and `get_cloudwatch_alarms` (state=ALARM) to see which alarms are firing.
4. **Gather evidence** — call `get_cloudwatch_logs` for the relevant log group, widening `minutes_back` if the incident started earlier.
5. **Correlate** — match alarm times with log errors and recent deployments before proposing a fix.
6. **Propose remediation** — recommend the least invasive fix first (restart process, retry deployment, roll back stack), and state any AWS permissions required.

## Common failure patterns
| Symptom | Likely cause | First check |
|---|---|---|
| Instance `unreachable` in status checks | Failed system check (host) vs instance check (OS) | `get_ec2_instance_status` |
| App errors spiking | New deploy or dependency failure | `get_cloudwatch_logs` around deploy time |
| Alarm firing for CPU/memory | Traffic change or memory leak | Alarm reason + instance metrics |
| Stack `UPDATE_ROLLBACK_*` | Failed resource in change set | `describe_cloudformation_stack` reason field |

## Escalation
Escalate to the AWS account owner when: IAM permission errors block diagnosis, a failed system check requires host replacement, or a stack rollback cannot be cancelled safely.
