# RiftRewindProject - Echoes of the Rift

A generative AI-powered “memory album” for League of Legends players, transforming year-long match history and player stats into shareable stories and insights. Built for the Rift Rewind Hackathon using AWS and Riot Games APIs.

## Features

- Riot API data ingestion via AWS Lambda and API Gateway
- Automated ETL of match data using AWS Glue jobs
- ML-powered playstyle discovery and summary via Amazon SageMaker
- Generative narrative and highlight art with Amazon Bedrock
- React-based frontend, hosting player “Memory Album”
- Infrastructure as Code: AWS CDK and Terraform

## Structure
backend/
bedrock-prompts/
glue-jobs/
lambda/
sagemaker/
frontend/
react-app/
infrastructure/
cdk/
terraform/
README.md


## Getting Started

### Prerequisites

- AWS CLI, Python, Node.js, Terraform
- Riot Games API key
- AWS account; permissions for Lambda, S3, Glue, SageMaker, DynamoDB, Amplify

### Deployment

1. Clone this repo and configure AWS credentials.
2. Set your secrets in environment variables or as Terraform input.
3. Deploy with Terraform:

    ```
    cd infrastructure/terraform
    terraform init
    terraform apply
    ```

4. Build and deploy frontend:

    ```
    cd frontend/react-app
    npm install
    npm start
    ```

5. Use Lambda/API endpoints to trigger match ingestion.

### Customizing

- Edit `bedrock-prompts/narrative_prompts.json` for LLM creativity.
- Adapt Glue/SageMaker code to your schema and tuning.

## Contributing

Pull requests and issues welcome! See LICENSE for usage terms.

---

*Hack the Rift. Rewind your journey. Powered by AWS and Riot Games.*
# riftrewindproject
