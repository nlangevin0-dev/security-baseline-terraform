import boto3
import json

def lambda_handler(event, context):
    iam = boto3.client('iam')
    sns = boto3.client('sns')

    print("Received event:")
    print(json.dumps(event))

    detail = event.get ('detail', {})
    access_key_id = detail.get('resource', {}).get('accessKeyDetails', {}).get('accessKeyId')
    username = detail.get('resource', {}).get('accessKeyDetails', {}).get('userName')

    if not access_key_id or not username:
        print("Could not extract key or username from event")
        return {"statusCode": 400, "body": "Missing key details"}

    print(f"Disabling access key {access_key_id} for user {username}")

    iam.update_access_key(
        UserName=username,
        AccessKeyId=access_key_id,
        Status='Inactive'
    )

    sns.publish(
        TopicArn = 'arn:aws:sns:us-east-2:039624954820:security-alerts',
        Message = f'Access key {access_key_id} for user {username} has been disabled following security protocols.',
        Subject = 'Access Auto-Revoked'
    )

    print(f"Successfully disabled {access_key_id}")

    return {
        "statusCode": 200,
        "body": f"Disabled access key {access_key_id} for {username}"
    }
    