import boto3

ses = boto3.client("ses", region_name="us-east-1")


def lambda_handler(event, context):

    response = ses.send_email(
        Source="ahmedmaher.software@gmail.com",

        Destination={
            "ToAddresses": [
                "ahmedmahelove1@gmail.com"
            ]
        },

        Message={
            "Subject": {
                "Data": "Terraform State File Changed",
                "Charset": "UTF-8"
            },

            "Body": {
                "Text": {
                    "Data": "The Terraform state file has changed.",
                    "Charset": "UTF-8"
                }
            }
        }
    )

    print(response)

    return {
        "statusCode": 200,
        "body": "Email sent successfully"
    }
