# AWS Setup Guide - Free Tier Deployment

Quick reference guide for deploying the Blog Chat Platform to AWS Free Tier.

## Prerequisites Checklist

- [ ] AWS Account created
- [ ] AWS CLI installed
- [ ] Terraform installed (v1.0+)
- [ ] Claude API key obtained
- [ ] GitHub repository access

## Step 1: Install Tools

### macOS
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install AWS CLI
brew install awscli

# Install Terraform
brew install terraform

# Verify installations
aws --version
terraform --version
```

### Linux
```bash
# Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Install Terraform
wget -O- https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt update && sudo apt install terraform
```

### Windows
```powershell
# Install AWS CLI
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi

# Install Terraform using Chocolatey
choco install terraform

# Or download from: https://www.terraform.io/downloads
```

## Step 2: Configure AWS Account

### Create IAM User

1. Log in to AWS Console: https://console.aws.amazon.com
2. Navigate to **IAM** > **Users** > **Create user**
3. User details:
   - Username: `terraform-deploy`
   - Access type: ✅ Access key - Programmatic access
4. Attach permissions:
   - ✅ AmazonEC2FullAccess
   - ✅ AmazonVPCFullAccess
   - ✅ IAMFullAccess
5. Click **Create user**
6. **IMPORTANT**: Save the credentials:
   - Access Key ID
   - Secret Access Key

### Configure AWS CLI

```bash
aws configure
```

When prompted, enter:
```
AWS Access Key ID [None]: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key [None]: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
Default region name [None]: us-east-1
Default output format [None]: json
```

Verify configuration:
```bash
aws sts get-caller-identity
```

Expected output:
```json
{
    "UserId": "AIDAI...",
    "Account": "123456789012",
    "Arn": "arn:aws:iam::123456789012:user/terraform-deploy"
}
```

## Step 3: Create SSH Key Pair

### Method 1: AWS CLI (Recommended)
```bash
aws ec2 create-key-pair \
  --key-name blog-chat-key \
  --query 'KeyMaterial' \
  --output text > ~/.ssh/blog-chat-key.pem

chmod 400 ~/.ssh/blog-chat-key.pem
```

### Method 2: AWS Console
1. Go to **EC2** > **Network & Security** > **Key Pairs**
2. Click **Create key pair**
3. Name: `blog-chat-key`
4. Key pair type: **RSA**
5. Private key file format: **.pem**
6. Click **Create key pair**
7. Save file to `~/.ssh/blog-chat-key.pem`
8. Set permissions: `chmod 400 ~/.ssh/blog-chat-key.pem`

## Step 4: Get Your Public IP

```bash
curl -4 ifconfig.me
```

Save this IP address - you'll need it for `allowed_ssh_cidr`.

## Step 5: Configure Terraform

```bash
cd terraform
cp terraform.tfvars.example terraform.tfvars
```

Edit `terraform.tfvars`:
```hcl
aws_region = "us-east-1"
project_name = "blog-chat-platform"
environment = "dev"
instance_type = "t3.micro"
ssh_key_name = "blog-chat-key"

# Replace with YOUR IP from Step 4
allowed_ssh_cidr = ["123.45.67.89/32"]

# Your Claude API key
claude_api_key = "sk-ant-api03-..."

# Generate secure JWT secret
jwt_secret = "your-secure-random-string"

# Database password
db_password = "YourSecurePassword123!"
```

### Generate Secure JWT Secret

```bash
# macOS/Linux
openssl rand -base64 32

# Windows PowerShell
[Convert]::ToBase64String((1..32 | ForEach-Object { Get-Random -Maximum 256 }))
```

## Step 6: Deploy Infrastructure

### Initialize Terraform
```bash
terraform init
```

Expected output:
```
Terraform has been successfully initialized!
```

### Preview Changes
```bash
terraform plan
```

Review the resources that will be created:
- VPC and networking
- Security groups
- EC2 instance (t3.micro)
- Elastic IP
- IAM roles

### Apply Infrastructure
```bash
terraform apply
```

Type `yes` when prompted.

Deployment takes **5-10 minutes**.

### Save Outputs
```bash
terraform output > ../deployment-info.txt
cat ../deployment-info.txt
```

Example output:
```
application_urls = {
  "api_gateway" = "http://54.123.45.67:8080"
  "blog_api" = "http://54.123.45.67:8081"
  "chat_api" = "http://54.123.45.67:8082"
  "frontend" = "http://54.123.45.67:3000"
}
public_ip = "54.123.45.67"
ssh_command = "ssh -i ~/.ssh/blog-chat-key.pem ec2-user@54.123.45.67"
```

## Step 7: Verify Deployment

### SSH into Instance
```bash
ssh -i ~/.ssh/blog-chat-key.pem ec2-user@YOUR_IP
```

### Check Docker Services
```bash
# View running containers
docker-compose ps

# View logs
docker-compose logs -f

# Check specific service
docker-compose logs blog-service
```

### Exit SSH
```bash
exit
```

## Step 8: Access Application

Wait 5-10 minutes for all services to start, then:

**Frontend**: http://YOUR_IP:3000
**API Gateway**: http://YOUR_IP:8080

### Health Checks
```bash
# Replace YOUR_IP with actual IP
curl http://YOUR_IP:8080/actuator/health
curl http://YOUR_IP:8081/actuator/health
curl http://YOUR_IP:8082/actuator/health
```

Expected response:
```json
{"status":"UP"}
```

## Step 9: Configure GitHub Actions (Optional)

For automated CI/CD deployments:

1. Go to GitHub repository: Settings > Secrets and variables > Actions
2. Add these secrets:

| Secret Name | Value | Where to Find |
|------------|-------|---------------|
| `AWS_ACCESS_KEY_ID` | Your AWS access key | From Step 2 |
| `AWS_SECRET_ACCESS_KEY` | Your AWS secret key | From Step 2 |
| `AWS_REGION` | us-east-1 | From terraform.tfvars |
| `CLAUDE_API_KEY` | Your Claude API key | Your Claude account |
| `EC2_HOST` | Your EC2 public IP | From terraform output |
| `SSH_PRIVATE_KEY` | Contents of .pem file | `cat ~/.ssh/blog-chat-key.pem` |

3. Push code to trigger deployment:
```bash
git push origin main
```

## Troubleshooting

### Cannot SSH to Instance
```bash
# Check security group allows your IP
aws ec2 describe-security-groups \
  --group-ids $(terraform output -raw security_group_id)

# Verify your current IP hasn't changed
curl -4 ifconfig.me

# If IP changed, update terraform.tfvars and run:
terraform apply
```

### Services Not Running
```bash
# SSH to instance
ssh -i ~/.ssh/blog-chat-key.pem ec2-user@YOUR_IP

# Check cloud-init logs
sudo cat /var/log/cloud-init-output.log

# Restart services
cd ~/app
docker-compose down
docker-compose up -d --build

# Monitor logs
docker-compose logs -f
```

### Out of Memory
```bash
# SSH to instance
ssh -i ~/.ssh/blog-chat-key.pem ec2-user@YOUR_IP

# Add swap space
sudo dd if=/dev/zero of=/swapfile bs=128M count=8
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
echo '/swapfile swap swap defaults 0 0' | sudo tee -a /etc/fstab
```

## Cost Management

### Free Tier Limits
- **EC2 t3.micro**: 750 hours/month (1 instance running 24/7)
- **EBS Storage**: 30GB
- **Data Transfer**: 100GB outbound/month

### Monitor Costs
```bash
# View current month costs
aws ce get-cost-and-usage \
  --time-period Start=$(date -u -d "$(date +%Y-%m-01)" +%Y-%m-%d),End=$(date -u +%Y-%m-%d) \
  --granularity MONTHLY \
  --metrics BlendedCost
```

### Set Up Billing Alert
1. Go to AWS Billing Dashboard
2. Click **Billing Preferences**
3. Enable **Receive Billing Alerts**
4. Go to CloudWatch > Alarms > Create Alarm
5. Set threshold: $1
6. Add email notification

## Cleanup

When finished testing:

```bash
cd terraform
terraform destroy
```

Type `yes` to confirm.

This removes all AWS resources and stops charges.

## Next Steps

- [ ] Set up custom domain with Route53
- [ ] Configure SSL/TLS with Let's Encrypt
- [ ] Set up CloudWatch monitoring
- [ ] Configure automated backups
- [ ] Review security groups
- [ ] Set up CloudWatch alarms

## Support

- **Documentation**: See [terraform/README.md](terraform/README.md)
- **Issues**: Create issue on GitHub repository
- **AWS Support**: https://console.aws.amazon.com/support
