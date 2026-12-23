# GreenGrid Energy - Azure Architecture

## Project
Solar Farm Operations and Reliability Portal

## Cloud Platform
Microsoft Azure

## Infrastructure
- Azure Resource Group
- Azure Virtual Network
- Application Subnet
- Network Security Group
- Ubuntu Virtual Machine
- Azure Storage Account
- Azure Managed Identity

## Infrastructure Automation
Terraform

## Configuration Management
Ansible

## Application
Python Flask with HTML, CSS and JavaScript

## Containerization
Docker

## CI/CD
GitHub Actions

## Monitoring
Prometheus and Grafana

## Security
- Restricted network access
- Least-privilege identity
- Secure credential management
- Storage encryption

## Recovery
Versioned Docker image rollback and configuration backup

## Limitations
- Single VM is a single point of failure.
- No load balancer or high availability.
- Training environment, not production deployment.
## Network Design

### Virtual Network
Name: vnet-greengrid-dev
Address Space: 10.10.0.0/16

### Application Subnet
Name: subnet-app
Address Range: 10.10.1.0/24

### Network Security Group
Name: nsg-greengrid-app

### Network Access Rules
- SSH (22): Allow only from the approved administrator IP.
- HTTP (80): Allow application access for demonstration.
- HTTPS (443): Reserved for secure application access.
- Prometheus (9090): Internal access only.
- Grafana (3000): Internal or restricted administrator access only.
- All other unnecessary inbound traffic: Deny.

### Routing
- Use Azure's default VNet routing.
- Allow required outbound connectivity for package installation and deployment.

### Security Considerations
- Restrict administrative access.
- Do not expose monitoring services publicly.
- Use least-privilege access.
- Keep credentials outside source control.