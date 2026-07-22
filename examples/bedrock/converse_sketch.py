"""Bedrock Converse API sketch (boto3 if available)."""

from __future__ import annotations

import json
import os


MODEL_ID = os.environ.get(
    "BEDROCK_MODEL_ID",
    "anthropic.claude-3-haiku-20240307-v1:0",
)


def build_request(user_text: str) -> dict:
    return {
        "modelId": MODEL_ID,
        "messages": [
            {"role": "user", "content": [{"text": user_text}]},
        ],
        "inferenceConfig": {"maxTokens": 256, "temperature": 0.2},
    }


def main() -> None:
    request = build_request("Say hello in one short sentence.")
    print("request:")
    print(json.dumps(request, indent=2))

    try:
        import boto3  # type: ignore
    except ImportError:
        print("\nboto3 not installed — request shape only.")
        return

    client = boto3.client("bedrock-runtime")
    # IAM must allow bedrock:InvokeModel on this model in this region.
    response = client.converse(**request)
    text = response["output"]["message"]["content"][0]["text"]
    print("\nresponse:", text)


if __name__ == "__main__":
    main()
