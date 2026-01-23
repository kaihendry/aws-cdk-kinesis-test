.PHONY: install check synth deploy destroy

export CDK_DISABLE_CLI_TELEMETRY := true
export COMMIT_HASH := $(shell git rev-parse --short HEAD)

install:
	uv sync

check:
	uvx ty check

synth: check
	uv run cdk synth

deploy: synth
	uv run cdk deploy --require-approval never

destroy:
	uv run cdk destroy --force
