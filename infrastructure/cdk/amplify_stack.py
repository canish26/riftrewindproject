from aws_cdk import core, aws_amplify as amplify


class AmplifyStack(core.Stack):
    def __init__(self, scope: core.Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        amplify.App(self, "ReactAmplifyApp",
                    source_code_provider=amplify.GitHubSourceCodeProvider(
                        owner="canish26",
                        repository="RiftRewindProject",
                        oauth_token=core.SecretValue.secrets_manager("amplify-github-token")
                    )
                    )
