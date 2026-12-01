
# SecureTrack — End-to-End AWS 3-Tier Architecture (Multi-AZ)
## From Infrastructure Design to Highly Available, Secure and Scalable Application Deployment

> Designing, deploying, securing, monitoring, and operating a highly available, scalable, and resilient application infrastructure on AWS across multiple Availability Zones.

---

## Introduction

Throughout my professional experience in IT infrastructure, systems administration, and cloud architecture, I have worked with various technologies and environments, addressing challenges related to infrastructure reliability, security, scalability, and operational efficiency.

Over time, I realized that building effective cloud solutions requires much more than understanding individual AWS services.

It requires the ability to design complete architectures, understand how different infrastructure components interact, anticipate operational challenges, and make architectural decisions that balance performance, security, availability, and cost.

This realization led me to build and document a series of hands-on cloud engineering projects as part of my professional portfolio.

In my previous project, **End-to-End AWS Static Website Deployment**, I focused on deploying a secure and globally distributed static website on AWS, starting with a manual infrastructure setup and progressively introducing CI/CD automation using GitHub Actions.

While that project demonstrated the deployment and automation of a modern web hosting architecture, I wanted to take the next step by designing a more complex cloud environment involving:

- Multi-AZ infrastructure deployment.
- Private application servers.
- Managed relational databases.
- Network segmentation.
- Load balancing.
- Automatic scaling.
- Secure credential management.
- Infrastructure monitoring.
- Cost optimization.

This led to the creation of **SecureTrack**.

Through this project, my objective was to reproduce the infrastructure lifecycle of a real-world enterprise application, from initial architectural design to deployment, security, high availability, monitoring, troubleshooting, and cost management.

Rather than simply deploying an application on a single EC2 instance, I wanted to demonstrate how multiple AWS services could be integrated into a coherent, secure, scalable, and resilient cloud architecture.

More importantly, I wanted to understand not only how to build an infrastructure, but also how that infrastructure would behave when facing operational challenges such as server failures, database outages, increasing application traffic, and unexpected cloud expenditure.

This project represents another step in my journey toward building, operating, documenting, and progressively automating production-style cloud infrastructures.

---

## Project Overview

**SecureTrack** is a cybersecurity incident tracking application developed using Python and Flask, designed to demonstrate how a business application can be hosted within a secure, highly available, and scalable AWS cloud infrastructure.

The application serves as a practical use case for implementing a complete **Multi-AZ 3-tier architecture**, separating the infrastructure into three independent and interconnected layers:

- **Presentation Tier:** responsible for receiving and distributing incoming user requests.
- **Application Tier:** responsible for processing business logic and executing the Python/Flask application.
- **Data Tier:** responsible for securely storing and managing application data.

Each layer has a clearly defined responsibility, allowing the infrastructure to evolve, scale, and be maintained more independently.

Unlike traditional single-server deployments, SecureTrack introduces redundancy across multiple Availability Zones, controlled communication between infrastructure layers, centralized monitoring, and automated compute capacity management.

The architecture is designed around the following principles:

- High availability.
- Fault tolerance.
- Defense in depth.
- Network isolation.
- Scalability and elasticity.
- Least privilege access.
- Operational visibility.
- Cost awareness.

---

### 📌 Business Context

Modern organizations rely on applications that must remain available, secure, and responsive while adapting to changing business and operational requirements.

For a cybersecurity incident tracking application, infrastructure availability and data protection are particularly important.

Security teams need reliable access to incident information, while sensitive application data must remain protected from unauthorized access.

A traditional deployment based on a single server can introduce several limitations:

- Single points of failure.
- Limited scalability.
- Increased security exposure.
- Difficult infrastructure maintenance.
- Potential service interruptions during server failures.
- Limited visibility into application performance.
- Increased operational risk during infrastructure failures.
- Greater dependency on manual recovery procedures.

To address these challenges, I designed SecureTrack around AWS managed services and cloud-native architectural principles.

Rather than exposing application servers and database resources directly to the Internet, the infrastructure introduces controlled access between each architectural layer.

Application traffic is distributed across multiple EC2 instances, while the database architecture incorporates a Multi-AZ primary and standby design to support database resilience.

This approach demonstrates how an application can be hosted within an infrastructure designed for availability, security, scalability, and operational reliability.

---

### 📊 Project Architecture at a Glance

| Infrastructure Component | Configuration |
| --- | --- |
| Cloud Provider | Amazon Web Services (AWS) |
| Architecture Model | 3-Tier Architecture |
| Availability Zones | 2 |
| Virtual Private Cloud | 1 |
| VPC CIDR Block | 10.0.0.0/16 |
| Total Subnets | 6 |
| Public Subnets | 2 |
| Private Application Subnets | 2 |
| Private Database Subnets | 2 |
| Application Load Balancer | 1 |
| Auto Scaling Group | 1 |
| Minimum EC2 Capacity | 2 instances |
| Desired EC2 Capacity | 2 instances |
| Maximum EC2 Capacity | 4 instances |
| Database Engine | PostgreSQL |
| Database Architecture Design | Multi-AZ Primary and Standby |
| Internet Gateway | 1 |
| NAT Gateway | 1 |
| Application Framework | Python / Flask |
| Infrastructure Monitoring | Amazon CloudWatch |
| Credential Management | AWS Secrets Manager |
| Administrative Access | AWS Systems Manager |

---

### 🛠️ Project Implementation Approach

To better understand the dependencies and interactions between AWS services, I structured the project into eight progressive implementation phases.

| Phase | Focus Area | Main Objective |
| --- | --- | --- |
| Phase 0 | Architecture Design | Define the infrastructure and architectural decisions |
| Phase 1 | Networking | Establish a secure and segmented Multi-AZ network foundation |
| Phase 2 | Security | Implement access controls, identity management, and infrastructure protection |
| Phase 3 | Database | Deploy the managed PostgreSQL database layer |
| Phase 4 | Compute | Configure and deploy the application servers |
| Phase 5 | Load Balancing | Distribute application traffic and monitor target health |
| Phase 6 | Auto Scaling | Maintain application capacity and improve infrastructure resilience |
| Phase 7 | Monitoring & Cost Management | Monitor infrastructure performance and analyze cloud expenditure |

Each phase builds upon the previous one, creating a progressive journey from architectural design to cloud infrastructure operations.

The infrastructure was initially deployed manually using the AWS Management Console.

This approach allowed me to:

- Configure each AWS service individually.
- Understand the underlying infrastructure mechanisms.
- Analyze dependencies between AWS resources.
- Validate network connectivity.
- Troubleshoot real deployment issues.
- Understand the operational implications of architectural decisions.
- Establish a strong foundation for future infrastructure automation.

Rather than immediately abstracting the infrastructure through automation tools, I wanted to first understand how the different components work together.

This manual implementation establishes the foundation for the future evolution of SecureTrack toward Infrastructure as Code and automated CI/CD workflows.

---

## 🎯 Project Objectives

The primary objective of this project was to design and deploy a production-style AWS infrastructure that demonstrates the fundamental principles of modern cloud architecture.

The project focuses on seven major architectural and operational objectives.

---

### 1. High Availability and Fault Tolerance

One of the fundamental objectives of SecureTrack was to design an infrastructure capable of maintaining application availability despite individual component failures.

Rather than relying on a single server or a single Availability Zone, the architecture introduces redundancy across both the application and database layers.

The high availability strategy is based on:

- Infrastructure distribution across two Availability Zones.
- Six dedicated subnets separating public, application, and database resources.
- An internet-facing Application Load Balancer spanning both Availability Zones.
- Multiple EC2 application instances distributed across private subnets.
- An Auto Scaling Group configured with a minimum capacity of 2 instances.
- A desired application capacity of 2 EC2 instances.
- A maximum scaling capacity of 4 EC2 instances.
- Automatic replacement of unhealthy EC2 instances based on configured health checks.
- An Amazon RDS PostgreSQL Multi-AZ architecture design with a primary database and a standby database located in a separate Availability Zone.
- Managed database replication and automatic failover capabilities provided by RDS Multi-AZ when enabled.

This architecture is designed to reduce single points of failure across the application and database layers, improve infrastructure resilience, and minimize service disruption during infrastructure failures.

---

### 2. Security by Design

Security was integrated into the architecture from the initial design stage rather than being introduced after deployment.

The project follows a defense-in-depth approach combining network isolation, identity management, access controls, and secure credential handling.

The main security objectives include:

- Implementing network segmentation using public and private subnets.
- Preventing direct Internet access to application servers.
- Preventing public access to database resources.
- Controlling communication between infrastructure layers using Security Groups.
- Applying the principle of least privilege through AWS IAM roles.
- Avoiding hardcoded AWS credentials within application code.
- Managing sensitive database credentials using AWS Secrets Manager.
- Restricting database connections to authorized application servers.
- Enabling secure EC2 administration through AWS Systems Manager Session Manager.
- Avoiding the need for publicly exposed SSH access.

The objective is to ensure that every infrastructure component has access only to the resources and services required for its operation.

---

### 3. Scalability and Elasticity

Cloud infrastructures must be capable of adapting to changing application workloads without requiring constant manual intervention.

To address this requirement, SecureTrack incorporates elastic compute capacity through Amazon EC2 Auto Scaling.

The scalability objectives include:

- Implementing an Application Load Balancer to distribute incoming traffic.
- Deploying application instances across multiple Availability Zones.
- Using an Auto Scaling Group to maintain application capacity.
- Supporting automatic replacement of failed instances.
- Using a custom Amazon Machine Image to ensure consistent application server provisioning.
- Defining standardized instance configurations through EC2 Launch Templates.
- Supporting horizontal scaling based on configured scaling policies.
- Allowing application capacity to evolve independently from the database layer.

This approach establishes an infrastructure capable of adapting to changing workload requirements while maintaining a consistent deployment configuration.

---

### 4. Managed Database Integration and Resilience

The database layer is a critical component of SecureTrack because it stores persistent application and cybersecurity incident data.

Rather than installing and maintaining PostgreSQL directly on an EC2 instance, I selected Amazon RDS as the managed database service.

The main objectives include:

- Deploying a managed PostgreSQL database.
- Isolating the database within private database subnets.
- Restricting database access to authorized application servers.
- Separating application processing from persistent data storage.
- Managing database credentials securely through AWS Secrets Manager.
- Incorporating a Multi-AZ primary and standby database design.
- Supporting managed database failover capabilities.
- Reducing operational responsibilities associated with database infrastructure maintenance.
- Leveraging managed backup and recovery capabilities.

This approach establishes a secure and independent data layer while incorporating database availability into the overall infrastructure design.

---

### 5. Observability and Operational Reliability

Deploying an infrastructure is only one part of cloud engineering.

Understanding its behavior, identifying operational problems, and monitoring its performance are equally important.

The observability objectives include:

- Monitoring EC2 performance using Amazon CloudWatch.
- Analyzing CPU utilization.
- Tracking Application Load Balancer request metrics.
- Monitoring application response times.
- Tracking successful HTTP responses.
- Monitoring application instance health through Target Group health checks.
- Identifying infrastructure configuration and connectivity issues.
- Improving visibility into infrastructure behavior.

These monitoring capabilities provide a foundation for proactive infrastructure management and technical troubleshooting.

---

### 6. Cost Awareness and Optimization

A cloud architecture must not only be technically effective but also financially sustainable.

Throughout the project, I paid particular attention to understanding the financial implications of infrastructure decisions.

The cost management objectives include:

- Understanding how individual AWS resources generate costs.
- Identifying resources that continue generating charges after deployment.
- Analyzing unexpected expenditure using AWS Cost Anomaly Detection.
- Understanding the financial impact of NAT Gateway deployment.
- Monitoring Amazon EBS volumes and snapshots.
- Understanding Amazon RDS operating costs.
- Identifying unused or unnecessary infrastructure resources.
- Applying responsible resource cleanup practices.
- Evaluating architectural trade-offs between infrastructure resilience and cost.

This approach demonstrates the importance of cost awareness throughout the cloud infrastructure lifecycle.

---

### 7. Future Infrastructure Automation

Although the initial implementation focuses on manual deployment, SecureTrack was designed as a foundation for future infrastructure automation.

The next evolution of the project will focus on transforming the existing architecture into a reproducible and automated cloud environment.

Potential improvements include:

- Infrastructure as Code using Terraform.
- Automated infrastructure provisioning.
- Automated infrastructure validation and testing.
- CI/CD pipelines using GitHub Actions.
- Application containerization using Docker.
- Container image management using Amazon ECR.
- Container orchestration using Amazon ECS.
- Serverless container execution using AWS Fargate.
- HTTPS integration using AWS Certificate Manager.
- Custom domain management using Amazon Route 53.
- Enhanced monitoring and automated alerting.

The long-term objective is to evolve this manually deployed infrastructure into a repeatable, maintainable, and automated cloud platform.

---

## 🏗️ Global Architecture Overview

Before deploying any AWS resources, I designed the overall architecture to establish how the different infrastructure components would interact.

This initial design was essential for defining the responsibilities of each architectural layer and understanding the dependencies between networking, security, compute, database, and monitoring services.

From the beginning, my objective was to avoid building an infrastructure that depended on a single application server or a single Availability Zone.

I therefore adopted a **Multi-AZ 3-tier architecture**, combining network segmentation, redundant application servers, load balancing, automatic scaling, managed database services, secure credential management, and centralized monitoring.

![SecureTrack AWS 3-Tier Multi-AZ Architecture](./architecture-diagram.png)

The architecture is built within a custom Amazon VPC using the CIDR block `10.0.0.0/16`.

It spans two Availability Zones and consists of six dedicated subnets organized into three distinct infrastructure layers.

This design provides a foundation for high availability, network isolation, infrastructure scalability, and controlled communication between application components.

---

### 🌐 Network Architecture and IP Addressing

The network architecture was designed to clearly separate internet-facing infrastructure, application processing resources, and persistent database storage.

The VPC uses the following addressing configuration:

| Network Component | CIDR Block |
| --- | --- |
| SecureTrack VPC | 10.0.0.0/16 |

The VPC is divided into six dedicated subnets distributed across two Availability Zones.

| Network Layer | Availability Zone A | Availability Zone B |
| --- | --- | --- |
| Public Subnet | 10.0.1.0/24 | 10.0.2.0/24 |
| Private Application Subnet | 10.0.11.0/24 | 10.0.12.0/24 |
| Private Database Subnet | 10.0.21.0/24 | 10.0.22.0/24 |

Each Availability Zone contains:

- One public subnet.
- One private application subnet.
- One private database subnet.

This network organization establishes a clear separation between the three architectural layers.

#### Public Subnets

The public subnets support internet-facing infrastructure components, including:

- Application Load Balancer network interfaces.
- NAT Gateway placement in Availability Zone A.
- Connectivity through the Internet Gateway.

#### Private Application Subnets

The private application subnets host:

- EC2 application instances.
- The Python/Flask application.
- Application resources managed by the Auto Scaling Group.

These instances are not directly exposed to the public Internet.

#### Private Database Subnets

The private database subnets are dedicated to the Amazon RDS database layer.

They provide an isolated network environment for the primary and standby database design across both Availability Zones.

This structured network segmentation reduces the infrastructure attack surface and provides a foundation for controlling communication between application components.

---

### 🌐 Tier 1 — Presentation Layer

The presentation layer acts as the entry point for incoming application traffic.

It consists of an internet-facing **Application Load Balancer (ALB)** spanning the two public subnets across separate Availability Zones.

Rather than allowing users to communicate directly with the application servers, all incoming application requests pass through the Load Balancer.

Its main responsibilities include:

- Receiving incoming user requests.
- Distributing traffic across available application instances.
- Monitoring application instance health.
- Forwarding requests to healthy application targets during normal operation.
- Providing a centralized application entry point.
- Supporting Multi-AZ application traffic distribution.
- Preventing direct public exposure of backend application instances.

#### Presentation Layer Configuration

| Component | Configuration |
| --- | --- |
| Load Balancer Type | Application Load Balancer |
| Deployment Model | Internet-facing |
| Availability Zones | 2 |
| Network Placement | Public Subnets |
| Backend Targets | Private EC2 Application Instances |
| Target Protocol | HTTP |
| Application Target Port | 5000 |
| Health Monitoring | Target Group Health Checks |

By introducing an Application Load Balancer, the architecture separates public application access from the underlying compute infrastructure.

This also allows application traffic to continue being processed by available healthy instances when individual application servers become unavailable.

---

### 🖥️ Tier 2 — Application Layer

The application layer hosts the SecureTrack cybersecurity incident tracking application developed using Python and Flask.

Instead of deploying the application on a single EC2 instance, I designed a distributed compute layer across two Availability Zones.

The EC2 application instances are deployed within dedicated private subnets:

- **Availability Zone A:** `10.0.11.0/24`
- **Availability Zone B:** `10.0.12.0/24`

The instances execute the application business logic and communicate with the database and other AWS services required for application operation.

An EC2 Auto Scaling Group manages application capacity using a Launch Template and a custom Amazon Machine Image.

#### Auto Scaling Configuration

| Parameter | Configuration |
| --- | --- |
| Minimum Capacity | 2 instances |
| Desired Capacity | 2 instances |
| Maximum Capacity | 4 instances |
| Deployment Strategy | Multi-AZ |
| Network Placement | Private Application Subnets |
| Instance Provisioning | Launch Template and Custom AMI |
| Application Framework | Python / Flask |
| Application Port | 5000 |
| Administrative Access | AWS Systems Manager Session Manager |

The Auto Scaling Group is responsible for:

- Maintaining the required application capacity.
- Supporting consistent application instance provisioning.
- Replacing unhealthy instances according to configured health checks.
- Registering newly launched instances with the Target Group.
- Adjusting compute capacity when scaling policies require additional resources.

The Application Load Balancer distributes incoming requests across the available healthy application instances.

If an application instance becomes unavailable, traffic can continue to be processed by the remaining healthy instances.

This approach reduces dependency on individual servers and improves application-layer availability, scalability, and operational resilience.

Administrative access is handled through AWS Systems Manager Session Manager, avoiding the need to expose SSH access to the public Internet.

---

### 🗄️ Tier 3 — Data Layer

The data layer provides persistent storage for the SecureTrack cybersecurity incident tracking application.

To address database availability and infrastructure resilience, I designed the data layer around an **Amazon RDS PostgreSQL Multi-AZ architecture**.

The database architecture uses two dedicated private database subnets:

- **Availability Zone A:** `10.0.21.0/24`
- **Availability Zone B:** `10.0.22.0/24`

The target database architecture consists of:

- A primary PostgreSQL database instance responsible for application database operations.
- A standby database instance located in a separate Availability Zone.
- Synchronous database replication provided by the RDS Multi-AZ DB instance deployment model.
- Managed automatic failover capabilities.

#### Database Architecture Configuration

| Parameter | Configuration |
| --- | --- |
| Database Service | Amazon RDS |
| Database Engine | PostgreSQL |
| Database Deployment Design | Multi-AZ |
| Primary Database | Availability Zone A |
| Standby Database | Availability Zone B |
| Replication Model | Synchronous replication |
| Network Placement | Private Database Subnets |
| Public Accessibility | Disabled by design |
| Database Port | 5432 |
| Authorized Access | Application Layer |
| Credential Management | AWS Secrets Manager |
| Recovery Strategy | Managed Automatic Failover |

The Availability Zone assignments shown above represent the initial architecture design. Following a failover, the primary and standby roles can change.

---

#### Database High Availability Strategy

Under normal operating conditions, application instances communicate with the primary database through the Amazon RDS database endpoint.

When RDS Multi-AZ is enabled, the database service maintains a synchronized standby instance in another Availability Zone.

In the event of a primary database infrastructure failure, Amazon RDS can automatically promote the standby instance and update the database endpoint to point to the new primary instance.

This mechanism is designed to reduce database downtime and improve service continuity.

Existing database connections may need to be re-established during the failover process.

The standby database is dedicated to high availability and failover rather than serving application read traffic.

It is therefore important to distinguish this architecture from a traditional RDS Read Replica configuration, which is primarily used to scale read workloads.

---

#### Database Security

The database layer is isolated from direct public Internet access.

Database connections are restricted to authorized application instances through Security Group rules.

Sensitive database credentials are managed using AWS Secrets Manager rather than being hardcoded within the application source code.

By combining private network placement, managed database services, controlled access, secure credential management, and Multi-AZ redundancy, the database architecture is designed to provide a secure and resilient foundation for application data.

The database deployment configuration and its availability settings will be examined in detail during Phase 3.

---

### 🔐 Cross-Layer Security

Security is integrated throughout the entire architecture rather than treated as an independent component.

The infrastructure combines multiple complementary security mechanisms.

| Security Mechanism | Purpose |
| --- | --- |
| VPC | Isolated cloud network environment |
| Public and Private Subnets | Network segmentation |
| Security Groups | Controlled communication between infrastructure layers |
| IAM Roles | Secure AWS service access |
| Least Privilege | Restricted resource permissions |
| AWS Secrets Manager | Centralized database credential management |
| AWS Systems Manager | Secure remote administration |
| Private RDS Placement | Database isolation |
| Private EC2 Placement | Prevention of direct public access |

The communication model follows a controlled chain:

- Internet users communicate with the Application Load Balancer.
- The Application Load Balancer communicates with the application instances.
- The application instances communicate with the PostgreSQL database.
- Application instances access authorized AWS services through IAM roles.

Each infrastructure layer is designed to communicate only with the components required for its operation.

This approach reduces unnecessary exposure and establishes multiple layers of infrastructure protection.

---

### 🔄 How the Architecture Works

The SecureTrack architecture follows a controlled application request workflow.

#### Step 1 — User Access

A user accesses the SecureTrack application through the public endpoint of the Application Load Balancer.

#### Step 2 — Traffic Distribution

The Application Load Balancer receives the incoming request and distributes it to an available application instance registered within its Target Group.

#### Step 3 — Application Processing

The request is forwarded to an EC2 instance running the Python/Flask application inside a private application subnet.

The application processes the incoming request and executes the required business logic.

#### Step 4 — Secure Credential Retrieval

When database access is required, the application uses securely managed credentials retrieved from AWS Secrets Manager.

IAM roles provide the permissions required to interact with authorized AWS services.

#### Step 5 — Database Connectivity

The application establishes a connection to the Amazon RDS PostgreSQL database through the private network.

Communication between the application layer and database layer is controlled using Security Groups.

#### Step 6 — Database Processing

The PostgreSQL database processes the request and returns the required information to the application instance.

#### Step 7 — Application Response

The application generates a response, which is returned to the user through the Application Load Balancer.

#### Step 8 — Infrastructure Monitoring

Amazon CloudWatch provides operational visibility into infrastructure performance through EC2 and Application Load Balancer metrics.

Target Group health checks continuously evaluate application instance availability.

Meanwhile, the Auto Scaling Group maintains the required compute capacity and can replace unhealthy instances or adjust capacity according to configured scaling policies.

The NAT Gateway provides outbound Internet connectivity for private application instances when required, allowing them to download dependencies, install software updates, and access external services without accepting unsolicited inbound Internet connections.

---

## 🛡️ High Availability and Failure Recovery Strategy

High availability was a central consideration throughout the design of SecureTrack.

The objective was not simply to distribute infrastructure resources across multiple Availability Zones, but also to understand how the architecture would respond to different infrastructure failure scenarios.

The following scenarios describe the expected behavior of the architecture under the relevant service configurations.

They represent architectural recovery mechanisms rather than measured disaster recovery test results.

---

### Scenario 1 — Application Instance Failure

In traditional single-server architectures, the failure of an application instance can result in complete service interruption.

SecureTrack reduces this dependency by combining multiple EC2 instances, an Application Load Balancer, and an Auto Scaling Group.

If an EC2 application instance becomes unavailable:

1. The Application Load Balancer detects the unhealthy target through its configured health checks.
2. Incoming traffic is directed toward the remaining healthy application instances.
3. The Auto Scaling Group can identify and replace the failed instance based on its configured health checks.
4. A replacement instance is launched using the Launch Template.
5. The new instance is registered with the Target Group.
6. Once healthy, the replacement instance becomes eligible to receive application traffic.

This mechanism reduces the operational impact of individual server failures and supports automated compute recovery.

---

### Scenario 2 — Availability Zone Failure

The application infrastructure is distributed across two independent Availability Zones.

If one Availability Zone becomes unavailable, the Application Load Balancer can continue forwarding requests to available healthy application instances in the remaining Availability Zone.

The Auto Scaling Group can also attempt to restore the required compute capacity within available infrastructure locations.

This strategy reduces dependency on a single physical infrastructure location.

However, overall application continuity also depends on:

- Available compute capacity.
- Database availability.
- Application behavior during failures.
- The availability of shared infrastructure dependencies.
- The network connectivity required to provision replacement instances.

This design demonstrates the importance of considering infrastructure dependencies when implementing Multi-AZ architectures.

---

### Scenario 3 — Primary Database Failure

A database failure can have a significant impact on an application, even when its compute infrastructure remains available.

To address this risk, SecureTrack incorporates an Amazon RDS Multi-AZ primary and standby design.

With Multi-AZ enabled, if the primary PostgreSQL database becomes unavailable:

1. Amazon RDS detects the database infrastructure failure.
2. The standby database instance is promoted.
3. The RDS database endpoint is updated to point to the new primary instance.
4. Application instances re-establish their database connections.
5. Database operations resume once the failover process is complete.

This managed recovery mechanism reduces the need for manual database restoration and improves database-layer resilience.

The actual recovery duration depends on the failure conditions and application reconnection behavior.

---

### Scenario 4 — Unexpected Increase in Application Traffic

Application workloads can change over time, creating additional demand for infrastructure resources.

To address this requirement, SecureTrack uses an EC2 Auto Scaling Group with the following capacity configuration:

| Capacity Parameter | Number of Instances |
| --- | --- |
| Minimum Capacity | 2 |
| Desired Capacity | 2 |
| Maximum Capacity | 4 |

When additional compute capacity is required, configured scaling policies can trigger the launch of additional application instances.

The scaling workflow follows these steps:

1. A configured scaling policy identifies the need for additional capacity.
2. The Auto Scaling Group launches new EC2 instances.
3. The instances use the standardized Launch Template and Amazon Machine Image.
4. The new instances are registered with the Application Load Balancer Target Group.
5. Health checks validate application availability.
6. Healthy instances begin receiving application traffic.

When additional capacity is no longer required, scaling policies can reduce the number of instances while maintaining the configured minimum capacity.

This approach supports horizontal scalability and more efficient infrastructure resource utilization.

---

### ⚖️ Architectural Trade-Off — NAT Gateway

One of the important architectural decisions made during this project was the use of a single NAT Gateway located in Availability Zone A.

The NAT Gateway allows private application instances to initiate outbound Internet connections without requiring public IP addresses or accepting unsolicited inbound Internet traffic.

Deploying a single NAT Gateway reduces the overall infrastructure cost compared with deploying a dedicated NAT Gateway in each Availability Zone.

However, this configuration introduces a shared dependency for private resources that require outbound Internet connectivity.

If Availability Zone A becomes unavailable, private application instances in Availability Zone B that depend on this NAT Gateway may lose outbound Internet access.

This can affect:

- Software installation.
- Operating system updates.
- Application dependency downloads.
- Access to external APIs.
- Connectivity to AWS public service endpoints when alternative private connectivity is unavailable.
- Provisioning workflows that require Internet access.

For environments requiring stronger Availability Zone-level network resilience, the architecture could be improved by:

- Deploying a dedicated NAT Gateway in each Availability Zone.
- Configuring zone-specific private application route tables.
- Routing private application traffic through the NAT Gateway located in the same Availability Zone.
- Introducing appropriate VPC Endpoints for supported AWS services.
- Reducing unnecessary dependency on public Internet connectivity.

This trade-off highlights an important aspect of cloud architecture:

> High availability is not only about deploying redundant application servers. It also requires understanding shared infrastructure dependencies and balancing resilience, operational complexity, and cost.

---

### High Availability Summary

| Infrastructure Component | Resilience Mechanism |
| --- | --- |
| Application Load Balancer | Multi-AZ traffic distribution |
| Application Servers | Multiple EC2 instances across two Availability Zones |
| Compute Capacity | EC2 Auto Scaling Group |
| Instance Provisioning | Launch Template and Custom AMI |
| Instance Recovery | Health checks and automatic instance replacement |
| Database Architecture | RDS Multi-AZ primary and standby design |
| Database Recovery | Managed automatic failover when Multi-AZ is enabled |
| Network Architecture | Multi-AZ subnet distribution |
| Infrastructure Visibility | Amazon CloudWatch |
| Application Health | Target Group health checks |
| Outbound Connectivity | Single NAT Gateway with future redundancy improvement |

These mechanisms demonstrate how multiple AWS services can be combined to design a resilient application infrastructure while maintaining awareness of architectural limitations and cost considerations.

---

### ✅ Key Architectural Benefits

The SecureTrack architecture provides a foundation for implementing several important cloud architecture principles.

| Architectural Principle | Implementation |
| --- | --- |
| High Availability | Multi-AZ networking, Load Balancing, and Auto Scaling |
| Fault Tolerance | Distributed application instances and database failover design |
| Network Isolation | Dedicated public, private application, and private database subnets |
| Scalability | EC2 Auto Scaling with capacity ranging from 2 to 4 instances |
| Security | Security Groups, IAM roles, and private infrastructure |
| Credential Management | AWS Secrets Manager |
| Secure Administration | AWS Systems Manager Session Manager |
| Operational Visibility | Amazon CloudWatch and Target Group health checks |
| Managed Data Storage | Amazon RDS PostgreSQL |
| Infrastructure Consistency | Custom AMI and Launch Template |
| Cost Awareness | AWS Cost Anomaly Detection and resource lifecycle management |
| Maintainability | Separation of infrastructure responsibilities |
| Infrastructure Evolution | Foundation for Terraform and CI/CD automation |

The architecture demonstrates how different AWS services can work together to support a secure, scalable, and resilient business application.

It also establishes a foundation for future infrastructure improvements without requiring a complete redesign of the application environment.

---

## ⚙️ Technology Stack

SecureTrack combines application development technologies with AWS infrastructure services to demonstrate an end-to-end cloud engineering workflow.

---

### 💻 Application Development

| Technology | Purpose |
| --- | --- |
| Python | Application development and business logic |
| Flask | Lightweight Python web application framework |
| PostgreSQL | Relational database engine |
| Git | Source code version control |
| GitHub | Code repository and technical documentation |
| Visual Studio Code | Local application development environment |

---

### 🌐 Cloud Networking

| AWS Service / Component | Purpose |
| --- | --- |
| Amazon VPC | Isolated virtual network environment |
| Public Subnets | Hosting internet-facing infrastructure components |
| Private Application Subnets | Hosting private EC2 application instances |
| Private Database Subnets | Isolating database infrastructure |
| Internet Gateway | Internet connectivity for public infrastructure |
| NAT Gateway | Outbound Internet access for private application resources |
| Route Tables | Network traffic routing and segmentation |
| Availability Zones | Infrastructure distribution and resilience |
| Elastic IP | Static public IP addressing for the public NAT Gateway |

---

### 🖥️ Compute and Scalability

| AWS Service / Component | Purpose |
| --- | --- |
| Amazon EC2 | Hosting and executing the SecureTrack application |
| Amazon Machine Image (AMI) | Reusable application server image |
| EC2 Launch Template | Standardized application instance configuration |
| EC2 Auto Scaling | Application capacity management and instance replacement |
| Application Load Balancer | Distribution of incoming application traffic |
| Target Groups | Application instance registration and traffic routing |
| Health Checks | Application availability validation |

---

### 🗄️ Database and Storage

| AWS Service / Component | Purpose |
| --- | --- |
| Amazon RDS PostgreSQL | Managed relational database |
| RDS Multi-AZ | Database high availability and automatic failover design |
| DB Subnet Groups | Private database network placement |
| Amazon EBS | Persistent block storage for EC2 instances |
| EBS Snapshots | Storage backup and recovery capabilities |

---

### 🔐 Security and Access Management

| AWS Service / Component | Purpose |
| --- | --- |
| AWS IAM | Identity and permission management |
| IAM Roles | Secure access to AWS services without hardcoded AWS credentials |
| IAM Policies | Definition of authorized resource operations |
| Security Groups | Network traffic control between infrastructure layers |
| AWS Secrets Manager | Secure storage and retrieval of database credentials |
| AWS Systems Manager | Remote infrastructure administration |
| Session Manager | Secure EC2 access without public SSH exposure |
| Principle of Least Privilege | Restriction of unnecessary infrastructure permissions |

---

### 📈 Monitoring and Observability

| AWS Service / Component | Purpose |
| --- | --- |
| Amazon CloudWatch | Infrastructure performance monitoring |
| EC2 CPUUtilization | Compute resource utilization monitoring |
| ALB RequestCount | Application request volume monitoring |
| ALB TargetResponseTime | Application response time analysis |
| HTTPCode_Target_2XX_Count | Successful application response monitoring |
| Target Group Health Checks | Application instance health validation |

---

### 💰 Cost Management

| AWS Service / Practice | Purpose |
| --- | --- |
| AWS Cost Explorer | Cloud expenditure analysis |
| AWS Cost Anomaly Detection | Identification of unexpected AWS spending |
| Resource Lifecycle Management | Identification and cleanup of unnecessary resources |
| EBS Snapshot Management | Reduction of unnecessary storage expenditure |
| NAT Gateway Cost Analysis | Evaluation of networking expenditure and architectural trade-offs |
| Resource Cleanup | Prevention of unnecessary ongoing AWS charges |

---

### 🚀 Planned Infrastructure Improvements

The following technologies and architectural improvements represent the next evolution of SecureTrack rather than components of the initial manual implementation.

| Technology / Improvement | Planned Purpose |
| --- | --- |
| Terraform | Infrastructure as Code and reproducible provisioning |
| GitHub Actions | Automated CI/CD workflows |
| Docker | Application containerization |
| Amazon ECR | Container image storage and management |
| Amazon ECS | Container orchestration |
| AWS Fargate | Serverless container execution |
| AWS Certificate Manager | SSL/TLS certificate management |
| Amazon Route 53 | DNS and custom domain integration |
| VPC Endpoints | Private connectivity to supported AWS services |
| Multi-AZ NAT Gateway Deployment | Improved outbound network resilience |
| Amazon SNS | Automated infrastructure notifications |
| Infrastructure Testing | Automated validation of infrastructure configurations |
| Disaster Recovery Testing | Validation of infrastructure recovery behavior |

These improvements will progressively transform SecureTrack from a manually deployed cloud infrastructure into a more automated, reproducible, resilient, and maintainable environment.

---

## From Architecture to Implementation

With the project objectives, technology stack, high availability strategy, and global infrastructure architecture defined, the next step was to translate the architectural design into an operational AWS environment.

At this stage, I had established:

- A clear understanding of the three architectural layers.
- A Multi-AZ infrastructure deployment strategy.
- A structured network addressing plan.
- A security and access control model.
- An application scalability strategy.
- A database resilience design.
- An infrastructure monitoring approach.
- A cost management strategy.

However, a well-designed architecture diagram alone does not guarantee a functional infrastructure.

Every architectural decision must be translated into correctly configured AWS resources, validated through practical implementation, and evaluated against real operational constraints.

Rather than deploying resources independently, I followed a structured implementation approach, starting with the architectural decisions and network foundations that would support the entire infrastructure.

Every subsequent phase would build upon these foundations, progressively introducing security, database services, application servers, load balancing, automatic scaling, monitoring, and cost management.

The implementation journey begins with the architectural design and the decisions that shaped the SecureTrack infrastructure.

---
