import boto3
import json

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("RiftFriendComparison")


def lambda_handler(event, context):
    puuid1 = event.get("puuid1")
    puuid2 = event.get("puuid2")
    if not puuid1 or not puuid2:
        return {"statusCode": 400, "body": "Missing player puuids"}
    # Fetch winrates (mocked - adapt for real DynamoDB schema)
    stats1 = table.get_item(Key={"puuid": puuid1}).get("Item", {})
    stats2 = table.get_item(Key={"puuid": puuid2}).get("Item", {})
    user1wr = stats1.get("winrate", 0)
    user2wr = stats2.get("winrate", 0)
    return {
        "statusCode": 200,
        "body": json.dumps({
            "puuid1": puuid1, "winrate1": user1wr,
            "puuid2": puuid2, "winrate2": user2wr,
            "better": puuid1 if user1wr > user2wr else puuid2
        })
    }
