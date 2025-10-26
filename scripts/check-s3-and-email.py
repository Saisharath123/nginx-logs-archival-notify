import boto3
import os
s3 = boto3.client('s3')
bucket = os.getenv('BUCKET', 'logs-nginx-mumbai-sai')
for obj in s3.list_objects_v2(Bucket=bucket).get('Contents', []):
    print(obj['Key'])
