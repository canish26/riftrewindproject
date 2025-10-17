provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "raw_data" {
  bucket = "lol-raw-data"
  force_destroy = true
  tags = {
    Project = "RiftRewind"
  }
}

resource "aws_s3_bucket" "processed_data" {
  bucket = "lol-processed-data"
  force_destroy = true
  tags = {
    Project = "RiftRewind"
  }
}

resource "aws_iam_role" "lambda_exec" {
  name = "RiftLambdaExecutionRole"
  assume_role_policy = jsonencode({
    "Version": "2012-10-17",
    "Statement": [{
      "Action": "sts:AssumeRole",
      "Effect": "Allow",
      "Principal": {
        "Service": "lambda.amazonaws.com"
      }
    }]
  })
}

resource "aws_iam_role_policy_attachment" "lambda_basic_execution" {
  role       = aws_iam_role.lambda_exec.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_lambda_function" "riot_api_ingestion" {
  filename      = "../backend/lambda/riot_api_ingestion.zip"
  function_name = "riot_api_ingestion"
  role          = aws_iam_role.lambda_exec.arn
  handler       = "riot_api_ingestion.lambda_handler"
  runtime       = "python3.9"
  environment {
    variables = {
      RIOT_API_KEY = var.riot_api_key
      S3_BUCKET    = aws_s3_bucket.raw_data.bucket
    }
  }
}

resource "aws_apigatewayv2_api" "riot_api" {
  name          = "riot-api"
  protocol_type = "HTTP"
}

resource "aws_apigatewayv2_integration" "lambda_integration" {
  api_id             = aws_apigatewayv2_api.riot_api.id
  integration_type   = "AWS_PROXY"
  integration_uri    = aws_lambda_function.riot_api_ingestion.invoke_arn
}

resource "aws_apigatewayv2_route" "lambda_route" {
  api_id    = aws_apigatewayv2_api.riot_api.id
  route_key = "POST /matches"
  target    = "integrations/${aws_apigatewayv2_integration.lambda_integration.id}"
}

output "riot_api_invoke_url" {
  value = aws_apigatewayv2_api.riot_api.api_endpoint
}

variable "riot_api_key" {
  description = "Riot Games API Key"
  type        = string
  sensitive   = true
}
