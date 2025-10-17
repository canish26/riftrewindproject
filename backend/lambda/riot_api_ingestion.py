import boto3
import requests
import os
import json

S3_BUCKET = os.environ.get("S3_BUCKET", "lol-raw-data")
RIOT_API_KEY = os.environ["RIOT_API_KEY"]


def lambda_handler(event, context):
    puuid = event.get("puuid")
    if not puuid:
        return {"statusCode": 400, "body": "Missing 'puuid'"}
    # Get last 20 matches for PUUID from Riot API (Americas region)
    url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count=20"
    headers = {"X-Riot-Token": RIOT_API_KEY}
    res = requests.get(url, headers=headers)
    if res.status_code != 200:
        return {"statusCode": res.status_code, "body": res.text}
    match_ids = res.json()

    s3 = boto3.client("s3")
    s3.put_object(Bucket=S3_BUCKET, Key=f"{puuid}/match_ids.json", Body=json.dumps(match_ids))
    return {"statusCode": 200, "body": f"Stored {len(match_ids)} match IDs for {puuid}"}
