import json
import random
import string
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('URLShortener')

def lambda_handler(event, context):
    body = json.loads(event['body'])
    long_url = body['longUrl']

    short_code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))

    table.put_item(Item={
        'shortkey': short_code,
        'longUrl': long_url
    })

    return {
        'statusCode': 200,
        'body': json.dumps({'shortCode': short_code})
    }
