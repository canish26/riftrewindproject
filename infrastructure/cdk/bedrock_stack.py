from aws_cdk import core, aws_iam

class BedrockStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        aws_iam.Role(self, "BedrockInvokeRole",
            assumed_by=aws_iam.ServicePrincipal("bedrock.amazonaws.com")
        )
