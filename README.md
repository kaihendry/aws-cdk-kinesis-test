# ktest

The goal of this project is to experience the AWS CDK Kinesis Firehose alpha to stable migration.

## Background

Between CDK versions 2.180.0 and 2.233.0, the Kinesis Firehose constructs graduated from alpha (`aws_kinesisfirehose_alpha`) to stable (`aws_kinesisfirehose`).

This project starts with the **alpha API** (CDK 2.180.0) so you can practice migrating to the stable API.

## Alpha API (current)

```python
import aws_cdk.aws_kinesisfirehose_alpha as firehose
import aws_cdk.aws_kinesisfirehose_destinations_alpha as destinations

firehose.DeliveryStream(self, "DeliveryStream",
    source=firehose.KinesisStreamSource(source_stream),
    destination=destinations.S3Bucket(bucket),
)
```

## Stable API (target)

```python
from aws_cdk import aws_kinesisfirehose as firehose

firehose.DeliveryStream(self, "DeliveryStream",
    source=firehose.KinesisStreamSource(source_stream),
    destination=firehose.S3Bucket(bucket),
)
```

## Migration steps

1. Update `pyproject.toml` to use `aws-cdk-lib>=2.233.0` and remove alpha packages
2. Run `uv sync` to update dependencies
3. Run `uvx ty check` to catch broken imports immediately
4. Change imports from `aws_kinesisfirehose_alpha` to `aws_kinesisfirehose`
5. Change imports from `aws_kinesisfirehose_destinations_alpha` to `aws_kinesisfirehose`
6. Update destination class reference from `destinations.S3Bucket` to `firehose.S3Bucket`

## Type checking with ty

[ty](https://github.com/astral-sh/ty) is a fast type checker that catches import errors **before** running any code. This is valuable during CDK migrations because:

- **Shift left**: Catches missing imports instantly without executing `cdk synth`
- **No AWS credentials needed**: Type checking runs purely locally
- **Faster feedback**: Sub-second results vs several seconds for `cdk synth`

When you update CDK versions and remove alpha packages, `ty` immediately flags broken imports:

```
$ uvx ty check
error[unresolved-import]: Cannot resolve imported module `aws_cdk.aws_kinesisfirehose_alpha`
 --> ktest/stack.py:4:8
```

Note: `ruff check` (linter) does **not** catch missing imports - it only validates syntax and style. Type checkers like `ty`, `mypy`, or `pyright` actually resolve imports against installed packages.

## Deploy

Using the Makefile:

```bash
make install   # uv sync
make check     # uvx ty check
make synth     # type check + cdk synth
make deploy    # synth + cdk deploy
make destroy   # cdk destroy --force
```

Or manually:

```bash
uv sync
uv run cdk bootstrap  # first time only
uv run cdk deploy
```
