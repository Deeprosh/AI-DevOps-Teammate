# Runbook: EC2 Instance Troubleshooting

## Applies to
EC2 instances that are unreachable, failing health checks, or showing degraded application behavior.

## Prerequisites
- AWS credentials with `ec2:Describe*` and `cloudwatch:DescribeAlarms` permissions.
- Access to the AWS MCP server tools (`describe_ec2_instances`, `get_ec2_instance_status`, `get_cloudwatch_logs`).

## Procedure

### 1. Confirm instance state
```
describe_ec2_instances(state="running")
```
Verify the instance appears and note its state, type, and launch time. A very recent launch time may indicate a crash-triggered auto-scaling event.

### 2. Check status checks
```
get_ec2_instance_status(instance_id="i-xxxxx")
```
- **System reachability failed** → host-level problem (AWS hardware). Stop/start the instance to migrate hosts. Coordinate with the owner first.
- **Instance reachability failed** → OS or app problem. Proceed to logs.

### 3. Check firing alarms
```
get_cloudwatch_alarms(state="ALARM")
```
Note alarms referencing this instance (CPU, memory, status check).

### 4. Read application logs
```
get_cloudwatch_logs(log_group="/app/<service>", minutes_back=60)
```
Look for the first error, not the last. Increase `minutes_back` if nothing is found.

### 5. Remediation options (in order of preference)
1. Restart the affected service/process on the instance.
2. Reboot the instance (`aws ec2 reboot-instance`).
3. Stop/start the instance (changes public IP; use with Elastic IP).
4. Replace via auto-scaling (terminate the instance so ASG launches a healthy one).

### 6. Escalate
Escalate if: IAM errors block diagnosis, the instance fails system reachability repeatedly after stop/start, or data integrity is in question.
