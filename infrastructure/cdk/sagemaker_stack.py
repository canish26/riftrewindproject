from aws_cdk import aws_sagemaker, core

class SageMakerStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        aws_sagemaker.CfnModel(self, "SageMakerKMeansModel",
            execution_role_arn="your-execution-role-arn",
            primary_container={
                "image": "docker/image:tag",
                "modelDataUrl": "s3://lol-models/kmeans/model.joblib"
            }
        )
