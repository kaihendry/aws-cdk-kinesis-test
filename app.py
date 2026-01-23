#!/usr/bin/env python3
import os

import aws_cdk as cdk
from ktest.stack import KtestStack

app = cdk.App()
stack = KtestStack(
    app,
    "KtestStack",
    env=cdk.Environment(region="eu-west-2"),
)

# Store commit hash as stack output (no resource updates on redeploy)
commit_hash = (
    os.environ.get("COMMIT_HASH") or os.environ.get("GITHUB_SHA", "")[:7] or "unknown"
)
cdk.CfnOutput(
    stack,
    "CommitHash",
    value=commit_hash,
    description="Git commit hash of deployed code",
)

app.synth()
