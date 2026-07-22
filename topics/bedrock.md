# Bedrock

## What it is

**Amazon Bedrock** is AWS’s managed API for foundation models (Amazon, Anthropic, Meta, and others) without running GPU clusters yourself. You invoke models via AWS APIs/SDKs, control access with IAM, and optionally use higher-level features (Knowledge Bases, Agents, Guardrails) that sit on top of raw `InvokeModel` / Converse APIs.

## Why it exists

Enterprises want LLM capability inside existing AWS boundaries: VPC endpoints, CloudTrail, IAM, PrivateLink, regional data controls. Bedrock is the “call models like any other AWS service” path — useful when procurement, compliance, or networking already center on AWS.

## How it works

**Core path:**

1. Enable model access in the Bedrock console (account/region).
2. Call `InvokeModel` or the **Converse** API with a model ID and messages.
3. IAM authorizes `bedrock:InvokeModel` (and related actions) on specific model ARNs.
4. Optionally stream responses; meter usage in AWS billing.

**Higher-level:**

- **Knowledge Bases** — managed RAG-ish retrieval over your data stores.
- **Agents** — managed tool/action orchestration (similar problem space to [Agent Architectures](agent-architectures.md)).
- **Guardrails** — AWS-native policy filters (see also [AI Guardrails](ai-guardrails.md)).

Prefer Converse for chat/tooling portability across models; use raw Invoke when you need model-specific payload shapes.

## Security implications

- **IAM is the front door** — scope model IDs and actions; no `*` in production roles.
- **Network** — use VPC endpoints so prompts do not traverse the public internet unnecessarily.
- **Logging** — CloudTrail/model invocation logging may retain prompts; treat as sensitive.
- **Cross-account / confused deputy** — careful with resource-based policies and agent roles that call your Lambda/APIs.
- **Data residency** — pick regions deliberately; know where inference runs.

## Architecture

```mermaid
flowchart LR
  App[Your app] --> IAM[IAM auth]
  IAM --> Bedrock[Bedrock API]
  Bedrock --> Model[Foundation model]
  App --> KB[Knowledge Base]
  KB --> Bedrock
  App --> GR[Bedrock Guardrails]
  GR --> Bedrock
```

## Code examples

- [examples/bedrock](../examples/bedrock/) — boto3-shaped `InvokeModel` / Converse sketch
- Related: [RAG](rag.md), [AI Guardrails](ai-guardrails.md)
