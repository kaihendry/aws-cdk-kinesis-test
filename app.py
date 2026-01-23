#!/usr/bin/env python3
import os

import aws_cdk as cdk
from ktest.stack import KtestStack

app = cdk.App()
KtestStack(
    app,
    "KtestStack",
    env=cdk.Environment(region="eu-west-2"),
)

# Tag all resources with commit hash for traceability
commit_hash = os.environ.get("COMMIT_HASH") or os.environ.get("GITHUB_SHA", "")[:7] or "unknown"
cdk.Tags.of(app).add("commitHash", commit_hash)

app.synth()
