output "instance_id" {
  description = "EC2 instance ID"
  value       = aws_instance.app_server.id
}

output "public_ip" {
  description = "Elastic IP address"
  value       = aws_eip.app_server.public_ip
}

output "instance_public_dns" {
  description = "Public DNS name of the instance"
  value       = aws_instance.app_server.public_dns
}

output "vpc_id" {
  description = "VPC ID"
  value       = aws_vpc.main.id
}

output "security_group_id" {
  description = "Security group ID"
  value       = aws_security_group.app_server.id
}

output "application_urls" {
  description = "Application service URLs"
  value = {
    frontend    = "http://${aws_eip.app_server.public_ip}:3000"
    api_gateway = "http://${aws_eip.app_server.public_ip}:8080"
    blog_api    = "http://${aws_eip.app_server.public_ip}:8081"
    chat_api    = "http://${aws_eip.app_server.public_ip}:8082"
  }
}

output "ssh_command" {
  description = "SSH command to connect to the instance"
  value       = "ssh -i ~/.ssh/${var.ssh_key_name}.pem ec2-user@${aws_eip.app_server.public_ip}"
}

output "deployment_status_command" {
  description = "Command to check deployment status"
  value       = "ssh -i ~/.ssh/${var.ssh_key_name}.pem ec2-user@${aws_eip.app_server.public_ip} 'docker-compose ps'"
}
