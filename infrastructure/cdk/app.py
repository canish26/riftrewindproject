from aws_cdk import core
from lambda_stack import LambdaStack
from amplify_stack import AmplifyStack

app = core.App()
LambdaStack(app, "LambdaStack")
AmplifyStack(app, "AmplifyStack")
app.synth()
