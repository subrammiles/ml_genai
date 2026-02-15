
import time

import boto3, json

client = boto3.client("bedrock-runtime", region_name="us-east-1")


model_id = "anthropic.claude-3-haiku-20240307-v1:0"  # example ID

prompt = "\n\nHuman: Explain AWS Bedrock in simple terms.\n\nAssistant:"
body = json.dumps({
    "prompt": prompt,
    "max_tokens_to_sample": 150,
    "temperature": 0.5
})

response = client.invoke_model(
    modelId=model_id,
    body=body,
    contentType="application/json",
    accept="application/json"
)

result = json.loads(response["body"].read())
print("Generated text:")
print(result.get("completion"))
