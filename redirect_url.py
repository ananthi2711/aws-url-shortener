import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('URLShortener')

def lambda_handler(event, context):
    code = event['pathParameters']['code']

    response = table.get_item(Key={'shortkey': code})

    if 'Item' not in response:
        return {'statusCode': 404, 'body': 'Link not found'}

    long_url = response['Item']['longUrl']

    return {
        'statusCode': 302,
        'headers': {'Location': long_url}
    }
