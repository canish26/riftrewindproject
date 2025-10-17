from aws_cdk import aws_lambda, aws_apigateway, core

class LambdaStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        riot_lambda = aws_lambda.Function(self, "RiotApiIngestion",
            runtime=aws_lambda.Runtime.PYTHON_3_9,
            handler="riot_api_ingestion.lambda_handler",
            code=aws_lambda.Code.from_asset("backend/lambda"),
            environment={
                "RIOT_API_KEY": "your-riot-api-key",
                "S3_BUCKET": "lol-raw-data"
            }
        )
        api = aws_apigateway.LambdaRestApi(self, "RiotApiGateway", handler=riot_lambda)
