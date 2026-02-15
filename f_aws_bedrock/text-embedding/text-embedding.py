import boto3
import json
import time
from botocore.exceptions import ClientError

client = boto3.client("bedrock-runtime", region_name="us-east-1")

text = "AWS Bedrock is a fully managed generative AI service."

body = json.dumps({
    "inputText": text
})

max_retries = 5
for attempt in range(max_retries):
    try:
        response = client.invoke_model(
            modelId="amazon.titan-embed-text-v2:0",
            body=body
        )

        embedding = json.loads(response["body"].read())["embedding"]
        print("Embedding length:", len(embedding))
        print(embedding)
        break

    except ClientError as e:
        if e.response["Error"]["Code"] == "ThrottlingException":
            wait_time = 2 ** attempt
            print(f"Throttled. Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
        else:
            raise
