#!/usr/bin/env python3
"""Extract CDKMetadata from all CloudFormation stacks across regions."""

import subprocess
import json
import zlib
import base64
import csv
import sys


def get_regions():
    result = subprocess.run(
        [
            "aws",
            "ec2",
            "describe-regions",
            "--query",
            "Regions[].RegionName",
            "--output",
            "json",
        ],
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def get_stacks(region):
    result = subprocess.run(
        [
            "aws",
            "cloudformation",
            "list-stacks",
            "--region",
            region,
            "--stack-status-filter",
            "CREATE_COMPLETE",
            "UPDATE_COMPLETE",
            "--query",
            "StackSummaries[].StackName",
            "--output",
            "json",
        ],
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout) if result.returncode == 0 else []


def get_template(stack, region):
    result = subprocess.run(
        [
            "aws",
            "cloudformation",
            "get-template",
            "--stack-name",
            stack,
            "--region",
            region,
            "--query",
            "TemplateBody",
            "--output",
            "json",
        ],
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout) if result.returncode == 0 else None


def decode_analytics(data):
    if data.startswith("v2:deflate64:"):
        data = data[13:]
    return zlib.decompress(base64.b64decode(data), 16 + zlib.MAX_WBITS).decode()


def extract_cdk_version(analytics):
    # Format: "2.180.0!aws-cdk-lib.{...}"
    if "!" in analytics:
        return analytics.split("!")[0].split("{")[0].strip(".")
    return "unknown"


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["region", "stack", "cdk_version", "analytics"])

    for region in get_regions():
        for stack in get_stacks(region):
            tpl = get_template(stack, region)
            if not tpl or "Resources" not in tpl:
                continue
            for name, res in tpl.get("Resources", {}).items():
                if res.get("Type") == "AWS::CDK::Metadata":
                    analytics = decode_analytics(res["Properties"]["Analytics"])
                    version = extract_cdk_version(analytics)
                    writer.writerow([region, stack, version, analytics])
