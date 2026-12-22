# Setup (run locally before starting the server):
#   cd aws-mcp-server
#   python3 -m venv venv
#   source venv/bin/activate
#
# Run the server:
#   pip install -r requirements.txt
#   python server.py

import json
import os
from datetime import datetime, timedelta

import boto3
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("aws-mcp-server")

AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")


def _session():
    return boto3.Session(region_name=AWS_REGION)


def _to_json(data) -> str:
    return json.dumps(data, indent=2, default=str)


@mcp.tool()
def list_s3_buckets() -> str:
    """List all S3 buckets in the account."""
    s3 = _session().client("s3")
    resp = s3.list_buckets()
    return _to_json({"buckets": [b["Name"] for b in resp.get("Buckets", [])]})


@mcp.tool()
def describe_ec2_instances(state: str = "") -> str:
    """Describe EC2 instances, optionally filtered by state (e.g. running, stopped)."""
    ec2 = _session().client("ec2")
    filters = [{"Name": "instance-state-name", "Values": [state]}] if state else []
    resp = ec2.describe_instances(Filters=filters)
    instances = []
    for r in resp.get("Reservations", []):
        for i in r.get("Instances", []):
            instances.append(
                {
                    "id": i.get("InstanceId"),
                    "state": i.get("State", {}).get("Name"),
                    "type": i.get("InstanceType"),
                    "public_ip": i.get("PublicIpAddress"),
                    "private_ip": i.get("PrivateIpAddress"),
                    "launch_time": i.get("LaunchTime"),
                }
            )
    return _to_json({"instances": instances, "count": len(instances)})


@mcp.tool()
def get_ec2_instance_status(instance_id: str) -> str:
    """Get detailed status (system + instance reachability) for one EC2 instance."""
    ec2 = _session().client("ec2")
    resp = ec2.describe_instance_status(InstanceIds=[instance_id])
    statuses = resp.get("InstanceStatuses", [])
    if not statuses:
        return _to_json({"error": f"No status found for {instance_id}"})
    return _to_json(statuses[0])


@mcp.tool()
def get_cloudwatch_logs(log_group: str, minutes_back: int = 30) -> str:
    """Fetch recent log events from a CloudWatch log group (last N minutes)."""
    logs = _session().client("logs")
    start = int((datetime.utcnow() - timedelta(minutes=minutes_back)).timestamp() * 1000)
    resp = logs.filter_log_events(
        logGroupName=log_group,
        startTime=start,
        interleaved=True,
    )
    events = [
        {"timestamp": e["timestamp"], "message": e["message"].rstrip()}
        for e in resp.get("events", [])
    ]
    return _to_json({"log_group": log_group, "events": events, "count": len(events)})


@mcp.tool()
def get_cloudwatch_alarms(state: str = "ALARM") -> str:
    """List CloudWatch alarms, optionally filtered by state (ALARM, OK, INSUFFICIENT_DATA)."""
    cw = _session().client("cloudwatch")
    kwargs = {"StateValue": state} if state else {}
    resp = cw.describe_alarms(**kwargs)
    alarms = [
        {
            "name": a["AlarmName"],
            "state": a.get("StateValue"),
            "reason": a.get("StateReason"),
            "updated": a.get("StateUpdatedTimestamp"),
        }
        for a in resp.get("MetricAlarms", [])
    ]
    return _to_json({"alarms": alarms, "count": len(alarms)})


@mcp.tool()
def describe_cloudformation_stack(stack_name: str) -> str:
    """Get the status and resources of a CloudFormation stack."""
    cf = _session().client("cloudformation")
    stack = cf.describe_stacks(StackName=stack_name)["Stacks"][0]
    resources = cf.describe_stack_resources(StackName=stack_name)["StackResources"]
    return _to_json(
        {
            "name": stack.get("StackName"),
            "status": stack.get("StackStatus"),
            "reason": stack.get("StackStatusReason"),
            "resources": [
                {
                    "logical_id": r["LogicalResourceId"],
                    "type": r["ResourceType"],
                    "status": r["ResourceStatus"],
                }
                for r in resources
            ],
        }
    )


if __name__ == "__main__":
    mcp.run()
