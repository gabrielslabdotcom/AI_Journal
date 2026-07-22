# Bedrock sketch

Shows the shape of a Bedrock Converse call with boto3. Requires AWS credentials and model access; the script prints the request payload if boto3 is missing so you can still read the flow.

## Run

```bash
# optional: pip install boto3
python converse_sketch.py
```

Set `BEDROCK_MODEL_ID` if you want a non-default model id.

## See also

[Bedrock topic](../../topics/bedrock.md)
