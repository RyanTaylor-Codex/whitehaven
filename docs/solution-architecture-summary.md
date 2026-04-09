# Whitehaven: Remote Operations Centre — Solution Architecture & Security Summary

## Solution Overview

A cloud-native platform deployed in an AWS Landing Zone Accelerator (LZA) environment that ingests plant telemetry and operational data, builds a governed industrial data platform, and applies ML/analytics to deliver real-time operational decision support for controllers and engineers.

## Architecture Layers

### 1. Industrial Data Ingestion

- Source systems: SCADA/CITECH, PI Historian, LIMS, CMMS, Mine Planning, SOP systems
- AWS IoT SiteWise Edge gateways at site collect and standardise telemetry
- Connectivity via secure VPN or Direct Connect (OT network protection)

#### Ingestion Options

| | Option A (Recommended) | Option B (Streaming) |
|---|---|---|
| Path | IoT SiteWise Edge → IoT SiteWise → S3 export | IoT SiteWise Edge → Kinesis Data Firehose → S3 |
| Best for | Structured asset data, asset modelling, OPC-UA native | Near real-time streaming, auto batching/compression, S3 partitioning |
| Alternative | — | Kinesis Data Streams for custom consumers |

### 2. Streaming Data Pipeline

- Amazon Kinesis + IoT SiteWise for real-time ingestion
- Supports high-frequency telemetry, operational events, real-time and historical analysis

### 3. Central Data Platform (Lakehouse)

- Amazon S3 as foundational data lake
- AWS Glue for cataloguing, transformation, and curation
- AWS Lake Formation for governance, lineage, and fine-grained access control

### 4. Analytics & Machine Learning

- Amazon SageMaker + AWS Managed Flink for process analytics and predictive models
- Outputs: forecasts, anomaly detection, driver attribution
- SageMaker MLOps pipelines for training, versioning, and deployment

### 5. Operational Decision Support

- Web application on ECS behind Application Load Balancer
- Dashboards and advisory tools surfacing:
  - Early risk detection
  - Driver attribution
  - Recommended operational actions

### 6. Application & User Access

- AWS WAF + Cognito for authentication and web protection
- Amazon DynamoDB for application data and decision tracking

## Landing Zone Baseline

Foundational landing zone established to support assessment/ingestion validation, governance baseline, pilot readiness, and scalable architectural patterns. Structural baseline for Pilot without over-engineering production controls during Assess Phase.

## Security Architecture

### Account & Environment Separation

- Multi-account architecture with dedicated accounts for sensitive data
- Workload isolation via VPCs/subnets per account or project

### Identity & Access Management

- Least privilege via IAM roles and policies
- Secure cross-account access via IAM
- Enterprise identity integration (Entra ID / SSO)
- Temporary credentials (no long-lived keys)

### Data Security

- Encryption at rest: AWS KMS CMKs (S3, RDS, DynamoDB, EBS)
- Encryption in transit: TLS 1.2+ enforced
- Secure ingestion: pre-signed URLs or Transfer Family
- Key separation per account/workload

### Network & Infrastructure

- Private subnets for sensitive workloads; no unnecessary internet exposure
- Security groups + NACLs for traffic restriction
- VPC endpoints for AWS services (S3, SageMaker, DynamoDB, Kinesis)
- Centralised Transit Gateway with VPC per workload account
- No public S3 access
- Strict Security Group segmentation

> OT environments require deterministic network paths and strict firewall policy sign-off.

### Logging, Monitoring & Compliance

- CloudTrail for API activity tracking
- AWS Config for continuous compliance
- GuardDuty / Security Hub for threat detection
- Inspector for vulnerability assessment
- Centralised audit account for log collection
- CloudWatch + S3 log archives for observability

### Application Security

- API Gateway with authentication
- Role-based access control for dashboards
- WAF protection against web attacks
- HTTPS for encrypted content delivery

### Operational Security

- Least privilege for all accounts and services
- Automated patching and updates
- Data lifecycle policies for POCs and sandboxes
- Immutable infrastructure patterns

## Delivery Approach

- All work conducted within Whitehaven's AWS account
- Whitehaven retains all sensitive data; Codex accesses remotely as needed
- Codex deploys LZA using automated infrastructure-as-code
- Governance enforced at every stage: account structure, network design, security controls, identity management
- Controlled change management, least-privilege access, and automated policy checks

## Key Contacts

| Name | Role | Email | Phone |
|---|---|---|---|
| <name> | <role> | <email> | <phone> |
