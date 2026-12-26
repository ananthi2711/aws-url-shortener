# AWS URL Shortener

A serverless URL shortener that converts long URLs into short links and redirects users to the original website.

## AWS Services Used
- AWS Lambda - creates short links and handles redirection
- Amazon API Gateway - provides the public API endpoint
- Amazon DynamoDB - stores the short code and original URL

## How It Works
1. User sends a long URL
2. Lambda generates a short code
3. The short code and long URL are saved in DynamoDB
4. When the short link is opened, Lambda finds the original URL
5. User is redirected to the original website

## Demo
https://lz3k901see.execute-api.ap-south-1.amazonaws.com/1PCqF9
