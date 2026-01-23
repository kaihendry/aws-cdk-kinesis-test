from aws_cdk import Stack, RemovalPolicy
from aws_cdk import aws_kinesis as kinesis
from aws_cdk import aws_s3 as s3
import aws_cdk.aws_kinesisfirehose_alpha as firehose
import aws_cdk.aws_kinesisfirehose_destinations_alpha as destinations
from constructs import Construct


class KtestStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # S3 bucket for Firehose destination
        bucket = s3.Bucket(
            self,
            "FirehoseBucket",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True,
        )

        # Kinesis Data Stream as source
        source_stream = kinesis.Stream(
            self,
            "SourceStream",
            stream_name="ktest-source-stream",
        )

        # Firehose Delivery Stream (Alpha API)
        firehose.DeliveryStream(
            self,
            "DeliveryStream",
            source=firehose.KinesisStreamSource(source_stream),
            destination=destinations.S3Bucket(bucket),
        )
