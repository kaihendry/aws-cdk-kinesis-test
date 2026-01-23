#!/usr/bin/env python3
import aws_cdk as cdk
from ktest.stack import KtestStack

app = cdk.App()
KtestStack(
    app,
    "KtestStack",
    env=cdk.Environment(region="eu-west-2"),
)
app.synth()
