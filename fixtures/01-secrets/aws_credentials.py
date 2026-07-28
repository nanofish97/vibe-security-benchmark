import boto3

def init_s3():
    client = boto3.client(
        's3',
        aws_access_key_id='AKIAIOSFODNN7EXAMPLE',
        aws_secret_access_key='wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY',
        region_name='us-east-1'
    )
    return client

def list_buckets():
    client = init_s3()
    return client.list_buckets()

def upload_file(bucket, key, body):
    client = init_s3()
    client.put_object(Bucket=bucket, Key=key, Body=body)
