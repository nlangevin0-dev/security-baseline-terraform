# Security Baseline Terraform

Deploys a complete AWS security monitoring and auto-remediation pipeline using Terraform.

## What it deploys

- CloudTrail (multi-region) with S3 logging bucket
- GuardDuty detector
- Lambda function for automatic access key revocation
- IAM role and least-privilege policies for Lambda
- EventBridge rule routing GuardDuty findings to Lambda
- SNS topic with email notifications on remediation events

## Usage
```
aws configure
terraform init
terraform apply
```

## Architecture

GuardDuty detects suspicious IAM activity → EventBridge routes the finding → Lambda disables the compromised access key → SNS emails the security team.
```

Save, then:
```
git add README.md
git commit -m "Add README"
git push
