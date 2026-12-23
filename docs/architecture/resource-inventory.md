# GreenGrid Energy - Azure Resource Inventory

## 1. Cloud Platform

Provider: Microsoft Azure
Environment: Development
Project: GreenGrid Energy

## 2. Planned Azure Resources

| Resource | Resource Name | Purpose |
|----------|---------------|---------|
| Resource Group | rg-greengrid-dev | Organize project resources |
| Virtual Network | vnet-greengrid-dev | Private cloud network |
| Subnet | subnet-app | Application network |
| Network Security Group | nsg-greengrid-app | Control network traffic |
| Public IP | pip-greengrid-app | Approved external connectivity |
| Network Interface | nic-greengrid-app | Connect VM to network |
| Virtual Machine | vm-greengrid-app | Host application |
| Storage Account | To be generated | Store backup and recovery files |
| Managed Identity | VM system-assigned identity | Approved workload identity |

## 3. Naming Standards

Resource naming format:

<resource-type>-greengrid-<environment>

Environment: dev

Examples:
- rg-greengrid-dev
- vnet-greengrid-dev
- nsg-greengrid-app

## 4. Resource Tags

Project: GreenGrid-Energy
Team: Individual
Environment: Development

## 5. Security Requirements

- Restrict SSH to an approved administrator IP.
- Restrict monitoring service access.
- Use an approved managed identity.
- Protect Terraform state files.
- Enable storage encryption.
- Do not commit passwords or access tokens.

## 6. Deployment Method

All planned Azure infrastructure resources will be
provisioned and managed using Terraform.

## 7. Resource Status

Status: Planned

No Azure resources have been provisioned yet.