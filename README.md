# S3 Lambda SES Alert

An event-driven AWS automation project that monitors changes in an Amazon S3 bucket and sends an email notification using AWS Lambda and Amazon SES.

## Architecture

S3 → Lambda → SES → Email

## How It Works

1. A file is uploaded or modified in the S3 bucket.
2. Amazon S3 generates an Object Created event.
3. The event triggers the AWS Lambda function.
4. Lambda uses Boto3 to call Amazon SES.
5. Amazon SES sends an email notification to the configured recipient.

## AWS Services

- Amazon S3
- AWS Lambda
- Amazon SES
- AWS IAM
- Amazon CloudWatch Logs

## Technologies

- Python
- Boto3
- AWS
- Event-Driven Architecture

## Project Structure

```text
s3-lambda-ses-alert/
├── lambda_function.py
└── README.md
