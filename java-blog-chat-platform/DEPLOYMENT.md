# Deployment Guide

This guide provides detailed instructions for deploying the Blog & Chat Platform to production environments.

## Table of Contents

- [Quick Start - AWS Free Tier with Terraform](#quick-start---aws-free-tier-with-terraform)
- [AWS Deployment Options](#aws-deployment-options)
- [Docker Production Setup](#docker-production-setup)
- [Environment Configuration](#environment-configuration)
- [Security Hardening](#security-hardening)
- [Monitoring & Logging](#monitoring--logging)

## Quick Start - AWS Free Tier with Terraform

**For the complete step-by-step Free Tier deployment guide with Terraform, see [terraform/README.md](terraform/README.md)**

### Quick Summary

1. **Install Prerequisites**:
   ```bash
   # Install Terraform
   brew install terraform  # macOS

   # Install AWS CLI
   brew install awscli     # macOS

   # Configure AWS
   aws configure
   ```

2. **Create SSH Key**:
   ```bash
   aws ec2 create-key-pair --key-name blog-chat-key \
     --query 'KeyMaterial' --output text > ~/.ssh/blog-chat-key.pem
   chmod 400 ~/.ssh/blog-chat-key.pem
   ```

3. **Deploy Infrastructure**:
   ```bash
   cd terraform
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your values
   terraform init
   terraform apply
   ```

4. **Configure GitHub Secrets** (for CI/CD):
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`
   - `AWS_REGION`
   - `CLAUDE_API_KEY`
   - `EC2_HOST` (from Terraform output)
   - `SSH_PRIVATE_KEY` (contents of .pem file)

5. **Access Application**:
   - Wait 5-10 minutes for deployment
   - Frontend: http://YOUR_IP:3000
   - API Gateway: http://YOUR_IP:8080

For complete instructions, see [terraform/README.md](terraform/README.md)

---

## AWS Deployment Options

The following sections describe alternative deployment methods for larger-scale production environments.

### Prerequisites

- AWS CLI installed and configured
- AWS account with appropriate permissions
- Domain name (optional but recommended)
- Anthropic API key

### Option 1: AWS Elastic Beanstalk

#### 1. Prepare Application

```bash
# Package each service
cd blog-service && mvn clean package -DskipTests
cd ../chat-service && mvn clean package -DskipTests
cd ../api-gateway && mvn clean package -DskipTests
```

#### 2. Create RDS Databases

```bash
# Blog Database
aws rds create-db-instance \
  --db-instance-identifier blog-db-prod \
  --db-instance-class db.t3.small \
  --engine postgres \
  --engine-version 15.3 \
  --master-username dbadmin \
  --master-user-password YOUR_SECURE_PASSWORD \
  --allocated-storage 20 \
  --vpc-security-group-ids sg-xxxxxxxxx \
  --db-subnet-group-name your-subnet-group \
  --backup-retention-period 7 \
  --preferred-backup-window "03:00-04:00" \
  --preferred-maintenance-window "sun:04:00-sun:05:00" \
  --publicly-accessible false

# Chat Database
aws rds create-db-instance \
  --db-instance-identifier chat-db-prod \
  --db-instance-class db.t3.small \
  --engine postgres \
  --engine-version 15.3 \
  --master-username dbadmin \
  --master-user-password YOUR_SECURE_PASSWORD \
  --allocated-storage 20 \
  --vpc-security-group-ids sg-xxxxxxxxx \
  --db-subnet-group-name your-subnet-group \
  --backup-retention-period 7 \
  --publicly-accessible false
```

#### 3. Deploy Services

```bash
# Initialize Elastic Beanstalk
eb init -p docker blog-chat-platform --region us-east-1

# Create environment
eb create production-env \
  --instance-type t3.medium \
  --envvars \
    DB_HOST=blog-db-prod.xxxxxxxxx.us-east-1.rds.amazonaws.com,\
    DB_PASSWORD=YOUR_SECURE_PASSWORD,\
    CLAUDE_API_KEY=sk-ant-your-key-here

# Deploy
eb deploy
```

### Option 2: AWS ECS (Elastic Container Service)

#### 1. Create ECR Repositories

```bash
# Create repositories for each service
aws ecr create-repository --repository-name blog-service
aws ecr create-repository --repository-name chat-service
aws ecr create-repository --repository-name api-gateway
aws ecr create-repository --repository-name frontend
```

#### 2. Build and Push Docker Images

```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com

# Build and push each service
for service in blog-service chat-service api-gateway frontend; do
  docker build -t $service ./$service
  docker tag $service:latest YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/$service:latest
  docker push YOUR_ACCOUNT_ID.dkr.ecr.us-east-1.amazonaws.com/$service:latest
done
```

#### 3. Create ECS Cluster

```bash
aws ecs create-cluster --cluster-name blog-chat-cluster
```

#### 4. Create Task Definitions

Create task definition JSON files for each service and register them:

```bash
aws ecs register-task-definition --cli-input-json file://blog-service-task.json
aws ecs register-task-definition --cli-input-json file://chat-service-task.json
aws ecs register-task-definition --cli-input-json file://api-gateway-task.json
```

#### 5. Create ECS Services

```bash
aws ecs create-service \
  --cluster blog-chat-cluster \
  --service-name blog-service \
  --task-definition blog-service:1 \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}"
```

### Option 3: EC2 Instances

#### 1. Launch EC2 Instances

```bash
# Launch instance
aws ec2 run-instances \
  --image-id ami-xxxxxxxxx \
  --instance-type t3.medium \
  --key-name your-key-pair \
  --security-group-ids sg-xxxxxxxxx \
  --subnet-id subnet-xxxxxxxxx \
  --user-data file://user-data.sh
```

#### 2. Install Dependencies on EC2

```bash
# SSH into instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Install Docker
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" \
  -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

#### 3. Deploy Application

```bash
# Clone repository
git clone your-repo-url
cd java-blog-chat-platform

# Set environment variables
export CLAUDE_API_KEY=your-key
export DB_HOST=your-rds-endpoint

# Start services
docker-compose -f docker-compose.prod.yml up -d
```

## Docker Production Setup

### Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  api-gateway:
    image: your-registry/api-gateway:latest
    ports:
      - "80:8080"
    environment:
      - SPRING_PROFILES_ACTIVE=production
      - BLOG_SERVICE_URL=http://blog-service:8081
      - CHAT_SERVICE_URL=http://chat-service:8082
    restart: always
    depends_on:
      - blog-service
      - chat-service

  blog-service:
    image: your-registry/blog-service:latest
    environment:
      - SPRING_PROFILES_ACTIVE=production
      - DB_HOST=${DB_HOST}
      - DB_PASSWORD=${DB_PASSWORD}
    restart: always

  chat-service:
    image: your-registry/chat-service:latest
    environment:
      - SPRING_PROFILES_ACTIVE=production
      - DB_HOST=${CHAT_DB_HOST}
      - DB_PASSWORD=${DB_PASSWORD}
      - CLAUDE_API_KEY=${CLAUDE_API_KEY}
    restart: always

  frontend:
    image: your-registry/frontend:latest
    ports:
      - "80:80"
    restart: always
```

## Environment Configuration

### Production Environment Variables

```bash
# Database
DB_HOST=your-rds-endpoint.rds.amazonaws.com
DB_PORT=5432
DB_NAME=blogdb
DB_USERNAME=dbadmin
DB_PASSWORD=your-secure-password

# Chat Database
CHAT_DB_HOST=your-chat-rds-endpoint.rds.amazonaws.com

# API Keys
CLAUDE_API_KEY=sk-ant-your-production-key

# Spring Configuration
SPRING_PROFILES_ACTIVE=production
SERVER_PORT=8080

# Logging
LOGGING_LEVEL_ROOT=INFO
LOGGING_LEVEL_COM_YOURCOMPANY=INFO
```

### AWS Secrets Manager Integration

```java
// Add to pom.xml
<dependency>
    <groupId>com.amazonaws.secretsmanager</groupId>
    <artifactId>aws-secretsmanager-caching-java</artifactId>
    <version>1.0.1</version>
</dependency>

// Configuration class
@Configuration
public class SecretsConfig {
    @Bean
    public String claudeApiKey() {
        SecretsManagerClient client = SecretsManagerClient.create();
        GetSecretValueRequest request = GetSecretValueRequest.builder()
                .secretId("prod/claude-api-key")
                .build();
        return client.getSecretValue(request).secretString();
    }
}
```

## Security Hardening

### 1. Update CORS Configuration

```yaml
# api-gateway/src/main/resources/application-production.yml
spring:
  cloud:
    gateway:
      globalcors:
        corsConfigurations:
          '[/**]':
            allowedOrigins:
              - "https://yourdomain.com"
              - "https://www.yourdomain.com"
            allowedMethods:
              - GET
              - POST
              - PUT
              - DELETE
```

### 2. Enable HTTPS

```bash
# Using Let's Encrypt with Certbot
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### 3. Configure Security Headers

```yaml
# Add to application.yml
server:
  ssl:
    enabled: true
    key-store: classpath:keystore.p12
    key-store-password: ${KEYSTORE_PASSWORD}
    key-store-type: PKCS12
```

### 4. Database Security

```sql
-- Create read-only user for blog service
CREATE USER blog_app WITH PASSWORD 'secure_password';
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO blog_app;

-- Revoke dangerous permissions
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
```

## Monitoring & Logging

### CloudWatch Integration

Add dependency:
```xml
<dependency>
    <groupId>com.amazonaws</groupId>
    <artifactId>aws-java-sdk-cloudwatch</artifactId>
    <version>1.12.x</version>
</dependency>
```

### Application Metrics

```yaml
management:
  metrics:
    export:
      cloudwatch:
        namespace: BlogChatPlatform
        enabled: true
```

### Log Aggregation

```yaml
logging:
  pattern:
    console: "%d{yyyy-MM-dd HH:mm:ss} - %msg%n"
  level:
    root: INFO
    com.yourcompany: DEBUG
  file:
    name: /var/log/application.log
    max-size: 10MB
    max-history: 30
```

### Health Checks

All services expose health endpoints at `/actuator/health`:

```bash
# Check service health
curl http://your-domain/blog/actuator/health
curl http://your-domain/chat/actuator/health
```

## Scaling Considerations

### Horizontal Scaling

- Use AWS Auto Scaling Groups
- Configure target tracking policies
- Set min/max instance counts

### Database Scaling

- Enable Read Replicas for read-heavy workloads
- Use Connection Pooling (HikariCP configured by default)
- Consider Amazon Aurora for better performance

### Caching Strategy

Add Redis for caching:

```yaml
spring:
  cache:
    type: redis
  redis:
    host: your-elasticache-endpoint
    port: 6379
```

## Backup Strategy

### Database Backups

```bash
# Automated backups via RDS
aws rds modify-db-instance \
  --db-instance-identifier blog-db-prod \
  --backup-retention-period 30 \
  --preferred-backup-window "03:00-04:00"
```

### Application State

- Store user uploads in S3
- Enable versioning on S3 buckets
- Configure lifecycle policies

## Rollback Procedure

```bash
# For Elastic Beanstalk
eb deploy --version previous-version-label

# For ECS
aws ecs update-service \
  --cluster blog-chat-cluster \
  --service blog-service \
  --task-definition blog-service:PREVIOUS_VERSION

# For Docker Compose
docker-compose down
git checkout previous-commit
docker-compose up -d
```

## Troubleshooting

### Service Health Issues

```bash
# Check logs
docker logs blog-service
docker logs chat-service

# Check database connectivity
docker exec -it blog-service psql -h $DB_HOST -U postgres -d blogdb

# Restart specific service
docker-compose restart blog-service
```

### Performance Issues

```bash
# Check resource usage
docker stats

# Scale services
docker-compose up -d --scale blog-service=3
```

---

For additional support, consult the main README or create an issue in the repository.
