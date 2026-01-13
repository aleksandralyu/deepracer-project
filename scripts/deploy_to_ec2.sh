#!/bin/bash
# Deploy configurations to EC2 instance

EC2_IP="13.50.240.122"
KEY_PATH="~/.ssh/deepracer-key.pem"

echo "📤 Deploying configs to EC2..."

scp -i ~/.ssh/deepracer-key.pem ec2_configs/custom_files/* ec2-user@13.50.240.122:~/deepracer-for-cloud/custom_files/

echo "✅ Deployment complete!"
