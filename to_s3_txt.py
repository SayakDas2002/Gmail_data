import boto3
import os
from configparser import ConfigParser

def s3(sender, time, id, folder_txt):
    # Load config.ini
    config = ConfigParser()
    config.read(os.path.join(os.path.dirname(__file__), "config.ini"))

    # Read values
    bucket = config['s3']['bucket']
    aws_access_key_id = config['s3']['aws_access_key_id']
    aws_secret_access_key = config['s3']['aws_secret_access_key']
    region = config['s3']['region']

    # Create boto3 client using config values
    s3 = boto3.client(
        's3',
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=region
    )

    # Build file path
    txt_file = os.path.join(folder_txt, f'{id}.txt')

    if os.path.exists(txt_file):
        s3.upload_file(txt_file, bucket, f'gmail/{sender}{time}/{id}.txt')