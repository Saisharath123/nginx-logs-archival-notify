import boto3, json, os
sns = boto3.client('sns')

def lambda_handler(event, context):
    topic_arn = os.getenv('SNS_TOPIC_ARN')
    msgs = []
    for record in event.get('Records', []):
        s3info = record['s3']
        bucket = s3info['bucket']['name']
        key = s3info['object']['key']
        msgs.append(f"New log file: s3://{bucket}/{key}")
    message = "\n".join(msgs) or "No records"
    sns.publish(TopicArn=topic_arn, Subject="New Nginx Log Uploaded", Message=message)
    return {"status": "ok", "count": len(msgs)}
