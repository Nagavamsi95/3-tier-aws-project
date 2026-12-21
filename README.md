# AWS Three-Tier Architecture Project

## Project Overview
This project demonstrates how to build and deploy a three-tier web application using AWS services.

The architecture separates the application into three layers:
1. Presentation Layer – Application Load Balancer
2. Application Layer – Private EC2 instance running Python Flask
3. Database Layer – Private Amazon RDS MySQL

## AWS Services Used
- Amazon VPC
- Public and Private Subnets
- Internet Gateway
- NAT Gateway
- Security Groups
- Amazon EC2
- AWS Systems Manager Session Manager
- Application Load Balancer
- Target Groups
- Amazon RDS MySQL

## Architecture Flow

Internet
   |
Application Load Balancer
   |
Private EC2 Instance
   |
Python Flask Application
   |
Private Amazon RDS MySQL

## Application Details

**Programming Language:** Python

**Framework:** Flask

**Database:** MySQL

**Database Connector:** PyMySQL

**Application Port:** 5000

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Home page |
| `/health` | Application health check |
| `/db` | Database connectivity test |

## Security Configuration

- Application Load Balancer accepts public HTTP traffic.
- EC2 is deployed in a private subnet.
- Application traffic is restricted to the ALB security group.
- RDS is not publicly accessible.
- MySQL access is restricted to the application security group.
- EC2 access is managed through Systems Manager Session Manager.

## Testing Results

- Flask application successfully deployed.
- Health endpoint returned HTTP 200.
- ALB successfully forwarded requests to EC2.
- Application successfully connected to RDS MySQL.

## Learning Outcomes

- AWS networking and VPC configuration
- Public and private subnet management
- Security Group configuration
- EC2 deployment
- RDS database connectivity
- Application Load Balancer configuration
- Python Flask deployment
- AWS Systems Manager

## Author
Nagavamsi95
