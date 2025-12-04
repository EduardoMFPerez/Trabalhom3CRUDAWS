# src/handlers/create_task.py
import json, uuid, os
import boto3

TABLE_NAME = os.getenv("TABLE_NAME", "Tasks")
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):
    body = json.loads(event.get("body") or "{}")
    for field in ["title", "description", "date"]:
        if field not in body:
            return {"statusCode": 400, "body": json.dumps({"error": f"Missing field: {field}"})}
    task_id = str(uuid.uuid4())
    item = {
        "task_id": task_id,
        "title": body["title"],
        "description": body["description"],
        "date": body["date"],
    }
    table.put_item(Item=item)
    return {"statusCode": 201, "body": json.dumps({"task_id": task_id, "item": item})}