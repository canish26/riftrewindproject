from aws_cdk import core, aws_glue as glue, aws_iam

class GlueStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        role = aws_iam.Role(self, "GlueJobRole",
            assumed_by=aws_iam.ServicePrincipal("glue.amazonaws.com"))
        glue.CfnJob(self, "ETLJob",
            role=role.role_arn,
            command=glue.CfnJob.JobCommandProperty(
                name="glueetl",
                script_location="s3://lol-processed-data/scripts/etl_match_data.py"
            ),
            max_capacity=2
        )
