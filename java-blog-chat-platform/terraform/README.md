# AWS Infrastructure - Terraform

This directory contains Terraform configuration for deploying the Blog Chat Platform to AWS using Free Tier resources.

## Architecture

- **EC2 Instance**: t3.micro (Free Tier eligible)
- **VPC**: Custom VPC with public subnet
- **Security Groups**: Configured for all services
- **Elastic IP**: Static IP address for the instance
- **Services**: All containerized services run on a single EC2 instance using Docker Compose

## Prerequisites

1. **AWS Account**: Free Tier eligible account
2. **AWS CLI**: Installed and configured
3. **Terraform**: Version 1.0 or higher
4. **SSH Key Pair**: Created in AWS EC2 console

## Setup Instructions

### 1. Configure AWS CLI

```bash
aws configure
```

Enter your:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., us-east-1)
- Default output format (json)

### 2. Create SSH Key Pair in AWS

```bash
# Via AWS Console:
# Go to EC2 > Key Pairs > Create key pair
# Download the .pem file and save it to ~/.ssh/

# Set permissions
chmod 400 ~/.ssh/your-key-name.pem
```

### 3. Configure Terraform Variables

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
```

Edit `terraform.tfvars` with your values:
- `ssh_key_name`: Name of your AWS key pair
- `allowed_ssh_cidr`: Your IP address for SSH access
- `claude_api_key`: Your Claude API key
- `jwt_secret`: A secure random string for JWT
- `db_password`: A secure database password

### 4. Initialize Terraform

```bash
terraform init
```

### 5. Review the Plan

```bash
terraform plan
```

### 6. Apply Infrastructure

```bash
terraform apply
```

Type `yes` when prompted.

## Outputs

After successful deployment, Terraform will output:

- **public_ip**: Your application's public IP address
- **application_urls**: URLs for all services
- **ssh_command**: Command to SSH into the instance

## Access Your Application

After deployment (wait 5-10 minutes for initial setup):

- **Frontend**: http://YOUR_IP:3000
- **API Gateway**: http://YOUR_IP:8080
- **Blog API**: http://YOUR_IP:8081
- **Chat API**: http://YOUR_IP:8082

## Monitoring Deployment

SSH into the instance:

```bash
ssh -i ~/.ssh/your-key-name.pem ec2-user@YOUR_IP
```

Check Docker Compose status:

```bash
docker-compose ps
docker-compose logs -f
```

## Cost Optimization

This setup is designed for AWS Free Tier:

- **EC2**: t3.micro (750 hours/month free)
- **EBS**: 20GB gp3 (30GB free)
- **Data Transfer**: 100GB outbound free
- **Elastic IP**: Free when attached to running instance

**Important**: Remember to destroy resources when not in use to avoid charges.

## Updating the Application

To update the application code:

```bash
ssh -i ~/.ssh/your-key-name.pem ec2-user@YOUR_IP
cd ~/app
git pull
docker-compose down
docker-compose up -d --build
```

## Destroying Infrastructure

When you're done:

```bash
terraform destroy
```

Type `yes` when prompted.

## Troubleshooting

### Services not starting

```bash
ssh -i ~/.ssh/your-key-name.pem ec2-user@YOUR_IP
sudo cat /var/log/cloud-init-output.log
docker-compose logs
```

### Cannot connect to instance

- Check security group allows your IP
- Verify SSH key permissions (chmod 400)
- Ensure Elastic IP is attached

### Out of memory issues

The t3.micro has 1GB RAM. If services fail to start:
- Increase swap space
- Consider upgrading to t3.small (not Free Tier)

## Security Notes

- Never commit `terraform.tfvars` to Git
- Rotate credentials regularly
- Restrict SSH access to your IP only
- Consider setting up CloudWatch alarms
- Enable AWS CloudTrail for audit logging
