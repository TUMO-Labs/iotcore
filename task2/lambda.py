import json
import boto3
import time

s3 = boto3.client("s3")

BUCKET = "task9-tumo"


def lambda_handler(event, context):

    print("EVENT:", event)

    file_name = f"iot_{int(time.time())}.json"

    s3.put_object(
        Bucket=BUCKET,
        Key=file_name,
        Body=json.dumps(event)
    )

    return {
        "statusCode": 200,
        "body": "Saved to S3"
    }
