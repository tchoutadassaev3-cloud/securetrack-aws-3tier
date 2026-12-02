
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

### 🌐 Tier 1 - Presentation Layer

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

### 🖥️ Tier 2 - Application Layer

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

### 🗄️ Tier 3 - Data Layer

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

#### Step 1 - User Access

A user accesses the SecureTrack application through the public endpoint of the Application Load Balancer.

#### Step 2 - Traffic Distribution

The Application Load Balancer receives the incoming request and distributes it to an available application instance registered within its Target Group.

#### Step 3 - Application Processing

The request is forwarded to an EC2 instance running the Python/Flask application inside a private application subnet.

The application processes the incoming request and executes the required business logic.

#### Step 4 - Secure Credential Retrieval

When database access is required, the application uses securely managed credentials retrieved from AWS Secrets Manager.

IAM roles provide the permissions required to interact with authorized AWS services.

#### Step 5 - Database Connectivity

The application establishes a connection to the Amazon RDS PostgreSQL database through the private network.

Communication between the application layer and database layer is controlled using Security Groups.

#### Step 6 - Database Processing

The PostgreSQL database processes the request and returns the required information to the application instance.

#### Step 7 - Application Response

The application generates a response, which is returned to the user through the Application Load Balancer.

#### Step 8 - Infrastructure Monitoring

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

### Scenario 1 - Application Instance Failure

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

### Scenario 2 - Availability Zone Failure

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

### Scenario 3 - Primary Database Failure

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

### Scenario 4 - Unexpected Increase in Application Traffic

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

### ⚖️ Architectural Trade-Off - NAT Gateway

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


# Phase 0 — Architecture Design

## 🧠 From Business Requirements to Cloud Architecture

Before opening the AWS Management Console or provisioning any infrastructure resources, I started by defining the architecture that would support the SecureTrack application.

One of the most important lessons I have learned throughout my experience in cloud infrastructure is that successful deployments begin with architectural decisions, not resource creation.

Creating EC2 instances, databases, or load balancers independently does not necessarily result in a reliable cloud infrastructure.

Every component must serve a specific purpose, communicate with other components securely, and contribute to the overall availability and operational efficiency of the application.

For SecureTrack, I approached the architecture by asking several fundamental questions:

- How should users access the application?
- How can application servers remain protected from direct Internet access?
- How can sensitive database resources be isolated?
- What happens if an application instance becomes unavailable?
- How can the infrastructure respond to increasing application traffic?
- How can database availability be maintained during infrastructure failures?
- How should credentials and administrative access be managed securely?
- How can infrastructure performance and expenditure be monitored?

These questions shaped the architectural decisions made throughout the project.

---

## 🎯 Phase 0 Objectives

The design phase focused on establishing the following foundations:

- A clear separation between presentation, application, and database layers.
- A structured Multi-AZ network architecture.
- A consistent IP addressing strategy.
- Controlled communication between infrastructure components.
- High availability and fault tolerance.
- Horizontal application scalability.
- Secure identity and credential management.
- Operational visibility and cost awareness.

---

## 🏗️ Architecture Design

The architecture was designed around a traditional 3-tier application model, implemented using AWS cloud-native services.

[View the full SecureTrack architecture diagram](./architecture-diagram.png)

Rather than concentrating all infrastructure components within a single Availability Zone, I designed the infrastructure across two Availability Zones.

This approach introduces redundancy at the network and application layers, together with a Multi-AZ database design.

The architecture separates infrastructure responsibilities as follows:

| Architecture Layer | AWS Components | Responsibility |
| --- | --- | --- |
| Presentation Layer | Application Load Balancer | Receive and distribute incoming application traffic |
| Application Layer | EC2, Auto Scaling Group | Execute application logic and process requests |
| Data Layer | Amazon RDS PostgreSQL | Store and manage persistent application data |
| Network Layer | VPC, Subnets, Route Tables, IGW, NAT Gateway | Provide controlled infrastructure connectivity |
| Security Layer | IAM, Security Groups, Secrets Manager | Protect infrastructure resources and sensitive information |
| Administration Layer | AWS Systems Manager | Provide secure administrative access |
| Monitoring Layer | Amazon CloudWatch | Monitor infrastructure performance and application traffic |

---

## 📐 Key Architectural Decisions

### Decision 1 — Adopt a 3-Tier Architecture

A single-server deployment would have been simpler to configure, but it would have introduced several architectural limitations.

The application, database, and public access mechanisms would have been tightly coupled, making independent scaling, maintenance, and security management more difficult.

I therefore selected a 3-tier architecture to separate infrastructure responsibilities.

| Single-Server Architecture | SecureTrack 3-Tier Architecture |
| --- | --- |
| Application and database potentially share resources | Independent application and database layers |
| Limited horizontal scalability | Application scaling through EC2 Auto Scaling |
| Greater dependency on a single server | Multiple application instances |
| Broader public exposure risks | Private backend infrastructure |
| More difficult independent maintenance | Clearly separated infrastructure responsibilities |

This architectural separation provides a stronger foundation for security, scalability, and maintainability.

---

### Decision 2 — Deploy Across Multiple Availability Zones

High availability was one of the central requirements of the project.

Rather than relying on infrastructure located within a single Availability Zone, I designed SecureTrack across two Availability Zones.

Each Availability Zone contains:

- One public subnet.
- One private application subnet.
- One private database subnet.

This distribution establishes the network foundation required to support redundant application instances and a resilient database architecture.

The Application Load Balancer spans both public subnets, while application instances are distributed across private subnets.

The database design incorporates a primary and standby configuration across separate Availability Zones.

The objective is to reduce dependency on individual infrastructure components and physical infrastructure locations.

---

### Decision 3 — Keep Backend Resources Private

Another important architectural decision was to minimize the public exposure of infrastructure resources.

Only the presentation layer requires direct accessibility from the Internet.

Application servers and database resources do not need to be publicly accessible.

I therefore designed the network around three distinct subnet categories:

- Public subnets.
- Private application subnets.
- Private database subnets.

The Application Load Balancer provides controlled public access to the application, while EC2 instances and Amazon RDS remain within private network environments.

This approach reduces unnecessary network exposure and establishes a defense-in-depth security model.

---

### Decision 4 — Use Managed Database Services

Instead of installing and maintaining PostgreSQL directly on an EC2 instance, I selected Amazon RDS PostgreSQL.

Managing a database independently would introduce additional responsibilities, including:

- Database infrastructure maintenance.
- Operating system administration.
- Database patching.
- Backup management.
- Replication configuration.
- Recovery procedures.

Amazon RDS reduces these operational responsibilities by providing managed database infrastructure.

The target architecture also incorporates RDS Multi-AZ capabilities to support synchronous replication and managed automatic failover when Multi-AZ is enabled.

This allows the database layer to be managed independently from the application infrastructure.

---

### Decision 5 — Implement Elastic Compute Capacity

To avoid dependency on a fixed number of application servers, I designed the application layer around Amazon EC2 Auto Scaling.

The planned capacity configuration was:

| Parameter | Configuration |
| --- | --- |
| Minimum Capacity | 2 instances |
| Desired Capacity | 2 instances |
| Maximum Capacity | 4 instances |
| Deployment Strategy | Multi-AZ |
| Provisioning Method | EC2 Launch Template |
| Server Image | Custom Amazon Machine Image |

This configuration establishes a minimum application capacity while allowing the infrastructure to accommodate additional instances when required.

Combined with the Application Load Balancer, Auto Scaling provides a foundation for horizontal scalability and automated instance replacement.

---

### Decision 6 — Centralize Credential Management

Sensitive information should never be hardcoded directly into application source code.

This is particularly important for database credentials and AWS access credentials.

I selected AWS Secrets Manager and IAM roles to establish a more secure credential management approach.

The architecture uses:

- AWS Secrets Manager for sensitive database credentials.
- IAM roles for authorized access to AWS services.
- Security Groups to control infrastructure communication.
- AWS Systems Manager Session Manager for administrative access.

This approach reduces the need to distribute permanent AWS access keys or expose administrative ports to the public Internet.

---

### Decision 7 — Balance Infrastructure Resilience and Cost

While designing SecureTrack, I also considered the financial implications of architectural decisions.

Cloud infrastructure can provide significant flexibility, but unnecessary resources and inefficient configurations can quickly increase operational expenditure.

One of the architectural trade-offs involved the NAT Gateway.

The initial design uses a single NAT Gateway in Availability Zone A to provide outbound Internet connectivity for private application resources.

Although deploying a NAT Gateway in each Availability Zone would improve outbound network resilience, it would also increase infrastructure costs.

For this implementation, I selected a single NAT Gateway while recognizing its limitations.

A future production deployment with stricter availability requirements could introduce:

- Dedicated NAT Gateways in each Availability Zone.
- Availability Zone-specific private route tables.
- VPC Endpoints for supported AWS services.
- Reduced dependency on public Internet connectivity.

This decision illustrates the importance of balancing technical requirements, operational resilience, and cloud expenditure.

---

## 📋 Phase 0 — Architecture Design Outcomes

At the end of the design phase, I had established a clear architectural blueprint for the SecureTrack infrastructure.

The design defined:

- 1 custom Amazon VPC.
- 2 Availability Zones.
- 6 dedicated subnets.
- 3 application architecture layers.
- 1 Internet-facing Application Load Balancer.
- 1 EC2 Auto Scaling Group.
- An application capacity ranging from 2 to 4 EC2 instances.
- A PostgreSQL database with a Multi-AZ primary and standby design.
- Centralized credential management.
- Secure administrative access.
- Infrastructure monitoring.
- A cost-aware networking strategy.

### ✅ Skills Demonstrated

- AWS Cloud Architecture Design.
- High Availability Design.
- Infrastructure Capacity Planning.
- Network Segmentation.
- Security Architecture.
- Architectural Trade-Off Analysis.
- Cloud Cost Awareness.
- Technical Architecture Documentation.

---

## 🔄 Transition to Networking

With the architecture clearly defined, the next step was to translate the design into actual AWS infrastructure.

Before deploying application servers, security policies, or database resources, I needed to establish the network environment in which all these components would operate.

The network would become the foundation of the entire SecureTrack infrastructure.

This led to the first practical implementation phase: **AWS Networking**.

---

# Phase 1 — Networking: Building the Multi-AZ Infrastructure Foundation

## 🌐 Phase 1 Overview

A secure and reliable cloud infrastructure begins with a properly designed network.

Before deploying the SecureTrack application or its supporting services, I needed to establish an isolated and structured networking environment capable of supporting all three architectural layers.

The objective was not simply to create a Virtual Private Cloud, but to build a network that would support:

- Multi-AZ infrastructure deployment.
- Controlled Internet connectivity.
- Private application servers.
- Isolated database resources.
- Secure communication between infrastructure layers.
- Future application scalability.

This phase focused on implementing the network architecture defined during Phase 0 using Amazon VPC and its associated networking components.

---

## 🎯 Networking Objectives

The main objectives of this phase were:

- Create a dedicated Virtual Private Cloud.
- Define an organized IP addressing strategy.
- Distribute subnets across two Availability Zones.
- Separate public, application, and database resources.
- Configure Internet connectivity through an Internet Gateway.
- Enable controlled outbound connectivity through a NAT Gateway.
- Establish dedicated routing configurations.
- Prepare the network for subsequent security, database, and compute deployments.

---

## 1️⃣ Step 1 — Amazon VPC Creation

### Creating an Isolated Cloud Network

The first step was to create a dedicated Virtual Private Cloud for the SecureTrack infrastructure.

Rather than relying on the default AWS VPC, I created a custom VPC to retain control over network addressing, subnet segmentation, routing, and infrastructure placement.

The VPC was configured with the following parameters:

| Parameter | Configuration |
| --- | --- |
| VPC Name | securetrack-vpc |
| IPv4 CIDR Block | 10.0.0.0/16 |
| Network Type | Private Virtual Network |
| Availability Strategy | Multi-AZ |
| Planned Number of Subnets | 6 |
| Architecture Model | 3-Tier |

The selected CIDR block, `10.0.0.0/16`, provides 65,536 IPv4 addresses before subnet-level reservations and allocation constraints.

This address space provides sufficient flexibility for the initial deployment while leaving room for future infrastructure expansion.

### VPC Overview

![SecureTrack VPC Overview](./screenshots/phase1-networking/vpc-overview.png)

The custom VPC establishes the logical network boundary for the SecureTrack infrastructure.

All subsequent infrastructure components, including the Application Load Balancer, EC2 instances, and Amazon RDS database, are associated with this network environment.

### Why a Custom VPC?

Using a custom VPC provides several advantages:

- Complete control over IP address allocation.
- Explicit network segmentation.
- Controlled routing configurations.
- Isolation from unrelated AWS workloads.
- Greater flexibility for future infrastructure expansion.
- A stronger foundation for infrastructure security.

With the VPC created, the next step was to organize the internal network into dedicated subnets.

---

## 2️⃣ Step 2 — Multi-AZ Subnet Configuration

### Designing the Network Segmentation

The next challenge was to determine where each infrastructure component should be deployed.

Rather than placing all resources within the same subnet, I divided the VPC into six dedicated subnets distributed across two Availability Zones.

Each subnet was assigned a specific architectural responsibility.

### Subnet Addressing Plan

| Subnet | Availability Zone | CIDR Block | Purpose |
| --- | --- | --- | --- |
| Public Subnet A | AZ A | 10.0.1.0/24 | Load Balancer and NAT Gateway connectivity |
| Public Subnet B | AZ B | 10.0.2.0/24 | Load Balancer connectivity |
| Private Application Subnet A | AZ A | 10.0.11.0/24 | EC2 application instances |
| Private Application Subnet B | AZ B | 10.0.12.0/24 | EC2 application instances |
| Private Database Subnet A | AZ A | 10.0.21.0/24 | RDS database layer |
| Private Database Subnet B | AZ B | 10.0.22.0/24 | RDS database layer |

Each subnet uses a `/24` CIDR block, providing:

- 256 total IPv4 addresses.
- 251 assignable IPv4 addresses after AWS reserves five addresses.

Across the six subnets, this provides a combined total of 1,506 assignable IPv4 addresses.

The remaining VPC address space is available for future network expansion.

### Subnets Configuration

![SecureTrack Multi-AZ Subnets Configuration](./screenshots/phase1-networking/subnets-configuration.png)

### 🌍 Public Subnets

The two public subnets were designed to support infrastructure components requiring Internet connectivity.

Their main responsibilities include:

- Hosting Application Load Balancer network interfaces.
- Providing connectivity through the Internet Gateway.
- Hosting the NAT Gateway in Availability Zone A.

The public subnets establish the controlled entry point for the application infrastructure.

### 🖥️ Private Application Subnets

The private application subnets were designed to host the EC2 instances running the SecureTrack Python/Flask application.

These subnets provide the network foundation for:

- Application server deployment.
- Multi-AZ compute distribution.
- EC2 Auto Scaling.
- Application Load Balancer target registration.
- Private database connectivity.

The application instances are designed to operate without direct public Internet exposure.

### 🗄️ Private Database Subnets

The private database subnets provide a dedicated network environment for the Amazon RDS PostgreSQL database.

Their purpose is to:

- Isolate database infrastructure.
- Support the RDS DB Subnet Group.
- Establish the network foundation for Multi-AZ database deployment.
- Restrict database communication to authorized application resources.

Separating the database layer from the application layer also allows routing and security configurations to be managed independently.

### Why Six Subnets?

Using six subnets instead of a smaller shared network provides several architectural benefits:

- Clear separation of infrastructure responsibilities.
- Improved network organization.
- Multi-AZ infrastructure placement.
- Independent routing configurations.
- Reduced unnecessary public exposure.
- Greater flexibility for future infrastructure changes.

At this stage, the logical network segmentation was established.

However, the public and private subnet connectivity still needed to be configured through appropriate gateways and route tables.

---

## 3️⃣ Step 3 — Internet Gateway Configuration

### Establishing Public Internet Connectivity

After creating the VPC and its subnets, the next step was to provide Internet connectivity for the presentation layer.

An Amazon VPC does not automatically provide Internet connectivity to its resources simply because it has been created.

To establish the required Internet connectivity, I created and attached an Internet Gateway to the SecureTrack VPC.

The Internet Gateway provides the network connection between the VPC and the public Internet.

### Internet Gateway Configuration

![SecureTrack Internet Gateway](./screenshots/phase1-networking/internet-gateway.png)

The Internet Gateway serves several architectural purposes:

- Establishes Internet connectivity for public infrastructure resources.
- Supports the internet-facing Application Load Balancer.
- Provides the Internet route required by the public NAT Gateway.
- Enables public subnet routing when the appropriate route tables are configured.

### Architectural Consideration

Attaching an Internet Gateway to a VPC does not automatically expose every infrastructure resource to the Internet.

Actual connectivity depends on additional factors, including:

- Subnet route table configuration.
- Public IP addressing where required.
- Security Group rules.
- Network Access Control Lists.

This distinction is essential when designing secure AWS networks.

The objective was to make the presentation layer publicly accessible while keeping application servers and database resources protected.

The Internet Gateway therefore establishes public connectivity without requiring the backend infrastructure to be directly exposed.

---

## 4️⃣ Step 4 — NAT Gateway Configuration

### Providing Outbound Connectivity for Private Resources

Once the public Internet connectivity was established, another networking requirement became apparent.

Although application servers were designed to operate inside private subnets, they still needed to initiate outbound connections for certain operations.

These operations may include:

- Downloading Python application dependencies.
- Installing operating system packages.
- Applying security updates.
- Accessing external APIs.
- Communicating with AWS public service endpoints.
- Accessing authorized external services.

Assigning public IP addresses directly to application instances would conflict with the network isolation objectives of the architecture.

To address this requirement, I introduced a public NAT Gateway.

The NAT Gateway allows private resources to initiate outbound connections without accepting unsolicited inbound Internet traffic.

### NAT Gateway Configuration

![SecureTrack NAT Gateway](./screenshots/phase1-networking/nat-gateway.png)

### NAT Gateway Architecture

The initial architecture uses one NAT Gateway deployed within the public subnet of Availability Zone A.

The intended outbound communication workflow is:

1. A private EC2 application instance initiates an external connection.
2. Its private subnet route table directs Internet-bound traffic toward the NAT Gateway.
3. The NAT Gateway translates the private source address for outbound communication.
4. Traffic exits the VPC through the Internet Gateway.
5. Response traffic returns through the established connection.
6. The NAT Gateway forwards the response to the originating private resource.

This design allows application instances to access required external services while remaining within private subnets.

### ⚖️ Cost and Availability Considerations

The use of a single NAT Gateway represents a deliberate cost-resilience trade-off within the architecture.

| Configuration | Initial Implementation | Enhanced Resilience Option |
| --- | --- | --- |
| NAT Gateways | 1 | 2 |
| Availability Zone Placement | AZ A | One per AZ |
| Outbound Connectivity | Shared NAT Gateway | AZ-specific NAT Gateways |
| Network Cost | Lower baseline cost | Higher baseline cost |
| AZ-Level Resilience | Shared dependency | Improved redundancy |

Although the single NAT Gateway supports the networking requirements of the initial implementation, it introduces a shared dependency for private resources.

If Availability Zone A becomes unavailable, application instances in Availability Zone B that depend on this NAT Gateway may lose outbound Internet connectivity.

For a production environment requiring stronger network resilience, I would consider deploying a dedicated NAT Gateway in each Availability Zone and introducing VPC Endpoints for supported AWS services.

---

## 5️⃣ Step 5 — Route Tables Configuration

### Defining How Network Traffic Should Flow

Creating subnets and networking gateways is only part of building a functional AWS network.

The infrastructure also requires explicit routing configurations to determine how network traffic moves between different destinations.

Route tables define the path that network traffic follows based on its destination.

For SecureTrack, I organized routing according to the responsibilities of each architectural layer.

The network design includes three main routing categories:

- Public route table.
- Private application route table.
- Private database route table.

Each routing category serves a different purpose.

### Route Tables Overview

![SecureTrack Route Tables Overview](./screenshots/phase1-networking/route-tables.png)

The separation of routing configurations allows each network layer to operate according to its connectivity requirements.

This approach also helps prevent unnecessary Internet routing within sensitive infrastructure layers.

---

## 6️⃣ Step 6 — Public Route Table Configuration

### Routing Public Traffic Through the Internet Gateway

The public subnets require Internet connectivity to support the internet-facing Application Load Balancer and the public NAT Gateway.

To establish this connectivity, the public route table directs Internet-bound traffic toward the Internet Gateway.

### Public Route Table

![SecureTrack Public Route Table](./screenshots/phase1-networking/public-route-table.png)

### Public Routing Design

| Destination | Target | Purpose |
| --- | --- | --- |
| 10.0.0.0/16 | Local | Communication within the VPC |
| 0.0.0.0/0 | Internet Gateway | Internet connectivity |

The local route supports communication between resources within the VPC.

The default route, `0.0.0.0/0`, directs traffic destined for addresses outside the VPC toward the Internet Gateway.

### Intended Subnet Associations

- Public Subnet A — `10.0.1.0/24`
- Public Subnet B — `10.0.2.0/24`

This routing configuration establishes the network foundation for the public presentation layer.

It also enables the public NAT Gateway to communicate with the Internet on behalf of authorized private resources.

---

## 7️⃣ Step 7 — Private Application Route Table Configuration

### Enabling Outbound Connectivity Without Public Exposure

Unlike the public subnets, the private application subnets do not require direct Internet routing through the Internet Gateway.

However, the application instances require controlled outbound connectivity for operational tasks.

To support this requirement, the private application route table directs Internet-bound traffic toward the NAT Gateway.

### Private Application Route Table

![SecureTrack Private Application Route Table](./screenshots/phase1-networking/private-app-route-table.png)

### Private Application Routing Design

| Destination | Target | Purpose |
| --- | --- | --- |
| 10.0.0.0/16 | Local | Internal VPC communication |
| 0.0.0.0/0 | NAT Gateway | Controlled outbound Internet connectivity |

### Intended Subnet Associations

- Private Application Subnet A — `10.0.11.0/24`
- Private Application Subnet B — `10.0.12.0/24`

This configuration allows application instances to communicate with resources within the VPC while initiating external connections through the NAT Gateway when required.

### Why This Configuration Matters

Application instances need to communicate with several infrastructure components:

- Application Load Balancer.
- Amazon RDS PostgreSQL.
- AWS Secrets Manager.
- AWS Systems Manager.
- External application dependencies.

The private application routing design supports these connectivity requirements without requiring direct public Internet access to the instances.

Network access authorization will be further restricted through Security Groups and IAM roles during the security implementation phase.

---

## 8️⃣ Step 8 — Private Database Route Table Configuration

### Establishing Database Network Isolation

The final networking configuration focused on the database layer.

Database resources contain persistent and potentially sensitive application information.

Unlike the application servers, the database layer does not require general-purpose outbound Internet connectivity through a NAT Gateway for the intended SecureTrack workload.

Its primary network requirement is communication with authorized application resources inside the VPC.

The database layer therefore uses a dedicated routing configuration designed around internal connectivity.

### Private Database Route Table

![SecureTrack Private Database Route Table](./screenshots/phase1-networking/private-db-route-table.png)

### Intended Database Routing Design

| Destination | Target | Purpose |
| --- | --- | --- |
| 10.0.0.0/16 | Local | Internal VPC communication |

The intended database subnet routing model excludes a default Internet route through either the Internet Gateway or NAT Gateway.

### Intended Subnet Associations

- Private Database Subnet A — `10.0.21.0/24`
- Private Database Subnet B — `10.0.22.0/24`

### Security Considerations

Private routing alone does not determine which infrastructure resources are authorized to connect to the database.

The local VPC route provides internal network reachability, while actual database access must be controlled through additional security mechanisms.

These include:

- Database Security Groups.
- Application Security Groups.
- Database authentication.
- Secure credential management.
- Private RDS deployment configuration.

These controls will be implemented and examined during the security and database phases.

By separating database routing from application routing, the architecture establishes a stronger network isolation model.

---

## 🔄 Complete Network Traffic Flow

With the networking components configured, the SecureTrack infrastructure establishes distinct traffic paths for incoming application requests, outbound application connections, and internal database communication.

### Incoming Application Traffic

```text
Internet Users
      |
      v
Internet Gateway
      |
      v
Application Load Balancer
      |
      v
Private EC2 Application Instances
      |
      v
Private Amazon RDS PostgreSQL
```

Incoming users communicate with the Application Load Balancer rather than directly accessing the application instances or database.

---

### Outbound Application Traffic

```text
Private EC2 Application Instance
      |
      v
Private Application Route Table
      |
      v
NAT Gateway
      |
      v
Internet Gateway
      |
      v
External Services / AWS Public Endpoints
```

This communication path supports application dependencies, software updates, and authorized external connectivity.

---

### Internal Database Communication

```text
EC2 Application Instances
      |
      v
VPC Internal Routing
      |
      v
Database Security Group
      |
      v
Amazon RDS PostgreSQL
```

Database communication remains within the VPC and does not require traffic to pass through the Internet Gateway or NAT Gateway.

---

## 📊 Networking Infrastructure Summary

At the end of this phase, the SecureTrack network foundation consisted of the following architectural components:

| Networking Component | Quantity | Purpose |
| --- | --- | --- |
| Custom VPC | 1 | Isolated cloud network |
| Availability Zones | 2 | Multi-AZ infrastructure placement |
| Public Subnets | 2 | Internet-facing infrastructure |
| Private Application Subnets | 2 | Private application compute resources |
| Private Database Subnets | 2 | Isolated database infrastructure |
| Total Subnets | 6 | Network segmentation |
| Internet Gateway | 1 | Public Internet connectivity |
| NAT Gateway | 1 | Controlled outbound connectivity |
| Route Table Categories | 3 | Layer-specific traffic routing |
| VPC Address Space | /16 | Infrastructure addressing |
| Subnet Address Space | /24 | Individual subnet addressing |

---

## 🧠 Key Networking Lessons

This phase reinforced several important cloud networking principles.

### 1. Network Isolation Requires More Than Private Subnets

Creating a private subnet alone does not automatically guarantee complete infrastructure security.

Effective isolation requires a combination of routing configurations, resource addressing, Security Groups, and access controls.

### 2. Internet Gateways and NAT Gateways Serve Different Purposes

An Internet Gateway supports Internet connectivity for appropriately configured public resources.

A NAT Gateway enables private resources to initiate outbound connections without requiring direct public Internet exposure.

Understanding this distinction is essential when designing secure AWS infrastructures.

### 3. Route Tables Define Reachability, Not Authorization

Route tables determine where network traffic can be directed.

Security Groups and other security mechanisms determine whether that communication is permitted.

Both mechanisms must work together to establish controlled infrastructure connectivity.

### 4. Multi-AZ Deployment Requires Dependency Analysis

Distributing subnets across multiple Availability Zones provides the foundation for a highly available architecture.

However, shared infrastructure dependencies, such as a single NAT Gateway, must also be considered when evaluating overall resilience.

### 5. Cost Awareness Begins at the Network Design Stage

Networking components can generate continuous operational costs.

NAT Gateways, data processing, public IPv4 addresses, and cross-Availability Zone data transfer can all contribute to infrastructure expenditure.

Understanding these costs during architecture design helps establish a more financially sustainable cloud environment.

---

## ✅ Phase 1 — Networking Outcomes

The networking phase established the infrastructure foundation required for the subsequent deployment of SecureTrack.

The implemented network provides:

- A dedicated and isolated Amazon VPC.
- A structured IPv4 addressing plan.
- Six subnets distributed across two Availability Zones.
- Separation between public, application, and database infrastructure.
- Internet Gateway connectivity.
- NAT Gateway connectivity for private application resources.
- Dedicated routing configurations for the different architectural layers.
- A foundation for Multi-AZ application deployment.
- A foundation for managed database integration.
- A structured environment for implementing infrastructure security.

The screenshots presented throughout this phase document the main networking resources created during the implementation.

---

## ⭐ Skills Demonstrated in Phase 1

- Amazon VPC Design and Configuration.
- IPv4 Addressing and CIDR Planning.
- Public and Private Subnet Configuration.
- Multi-AZ Network Architecture.
- Internet Gateway Configuration.
- NAT Gateway Configuration.
- AWS Route Table Management.
- Network Traffic Flow Analysis.
- Network Segmentation.
- Infrastructure Isolation.
- Cloud Networking Cost Awareness.
- AWS Management Console Deployment.
- Technical Documentation.

---

## 🔄 Transition to Phase 2 — Security

With the networking infrastructure established, SecureTrack now had a structured environment capable of supporting the presentation, application, and database layers.

However, network segmentation and routing configurations alone were not sufficient to guarantee secure communication.

The next challenge was to define exactly which infrastructure components were authorized to communicate, which AWS services application instances could access, and how administrative access and sensitive credentials would be managed.

For example:

- The Application Load Balancer must be able to communicate with application instances.
- Application instances must be able to communicate with the PostgreSQL database.
- Unauthorized resources must not be able to access the database.
- Application instances must retrieve database credentials securely.
- Administrative access must not require publicly exposed SSH ports.

To address these requirements, the next phase focuses on implementing Security Groups, IAM roles, secure administrative access, and credential management.

This marks the transition from building the network infrastructure to securing the cloud environment.

---


# Phase 2 — Security: Implementing a Defense-in-Depth Architecture

## 🔐 Phase 2 Overview

After establishing the Multi-AZ networking foundation, the next challenge was to secure the infrastructure and control how its different components communicate.

Although the network architecture already separated public, application, and database resources, network segmentation alone was not sufficient to establish a secure cloud environment.

I needed to define exactly which resources were authorized to communicate, which ports should be accessible, how application instances would interact with AWS services, and how sensitive database credentials would be managed.

Rather than applying a single security configuration to the entire infrastructure, I implemented a layered security model based on the principle of least privilege.

The objective was to ensure that each architectural component received only the access required for its specific responsibilities.

This phase focused on three complementary security areas:

- Network security through AWS Security Groups.
- Identity and access management through AWS IAM.
- Sensitive credential management through AWS Secrets Manager.

---

## 🎯 Security Objectives

The main objectives of this phase were:

- Establish controlled public access to the Application Load Balancer.
- Prevent direct Internet access to EC2 application instances.
- Restrict PostgreSQL database access to the application layer.
- Implement Security Group-based communication between infrastructure components.
- Avoid exposing administrative SSH ports.
- Establish secure instance administration through AWS Systems Manager.
- Avoid hardcoded AWS access credentials.
- Centralize database credential storage using AWS Secrets Manager.
- Prepare the infrastructure for secure application deployment.

---

## 🛡️ Security Architecture Overview

The SecureTrack infrastructure follows a layered security model in which each architectural tier has a dedicated Security Group.

| Security Group | Associated Resource | Primary Responsibility |
| --- | --- | --- |
| securetrack-alb-sg | Application Load Balancer | Control incoming public web traffic |
| securetrack-app-sg | EC2 Application Instances | Restrict application access to the ALB |
| securetrack-db-sg | Amazon RDS PostgreSQL | Restrict database access to application instances |

Instead of allowing unrestricted communication across the VPC, I designed the Security Groups to establish a controlled chain of access between the presentation, application, and database layers.

The intended communication model is:

```text
Internet Users
      |
      | HTTP / HTTPS
      v
Application Load Balancer
(securetrack-alb-sg)
      |
      | Authorized Application Traffic
      v
Private EC2 Application Instances
(securetrack-app-sg)
      |
      | PostgreSQL - TCP 5432
      v
Private Amazon RDS Database
(securetrack-db-sg)
```

This approach reduces unnecessary network exposure and establishes clear trust boundaries between infrastructure layers.

---

## 1️⃣ Step 1 — Application Load Balancer Security Group

### Securing the Public Entry Point

The first security component I configured was the Security Group dedicated to the Application Load Balancer.

Because the Load Balancer serves as the public entry point of the SecureTrack application, it requires a different security configuration from the backend resources.

Its responsibility is to receive authorized web traffic while preventing unnecessary network access.

I created a dedicated Security Group named:

`securetrack-alb-sg`

### ALB Security Group Configuration

![SecureTrack ALB Security Group](./screenshots/phase2-security/alb-security-group.png)

The initial Security Group was configured with two inbound rules:

| Traffic Type | Protocol | Port | Intended Source |
| --- | --- | --- | --- |
| HTTP | TCP | 80 | Internet |
| HTTPS | TCP | 443 | Internet |

The Security Group also contained one outbound permission entry at the time of configuration.

### Architectural Justification

By restricting the public entry point to standard web communication ports, the infrastructure avoids unnecessarily exposing application-specific and database ports to Internet users.

The Load Balancer acts as the intermediary between external users and the private application infrastructure.

This configuration establishes the foundation for:

- Centralized application access.
- Controlled public network exposure.
- Load-balanced application traffic.
- Future HTTPS integration.
- Separation between public and private infrastructure.

### HTTPS Consideration

Although TCP port 443 was included in the initial Security Group configuration, opening this port does not automatically enable HTTPS.

A complete HTTPS implementation requires:

- An HTTPS listener on the Application Load Balancer.
- A valid SSL/TLS certificate.
- Certificate integration with AWS Certificate Manager.
- Appropriate listener configuration.
- Optional HTTP-to-HTTPS redirection.

HTTPS integration remains a planned enhancement to the initial implementation.

---

## 2️⃣ Step 2 — Application Security Group

### Protecting the Private Compute Layer

Once the public access configuration was established, I focused on securing the EC2 instances responsible for executing the SecureTrack application.

Unlike the Application Load Balancer, these instances do not require direct public access.

Their primary responsibility is to receive application requests forwarded by the Load Balancer and communicate with authorized backend services.

I therefore created a dedicated Security Group named:

`securetrack-app-sg`

### Application Security Group Configuration

![SecureTrack Application Security Group](./screenshots/phase2-security/app-security-group.png)

The initial configuration contained one inbound permission entry:

| Traffic Type | Protocol | Port | Authorized Source |
| --- | --- | --- | --- |
| HTTP | TCP | 80 | securetrack-alb-sg |

The source of the inbound rule references the Application Load Balancer Security Group rather than an unrestricted IP address range.

This ensures that the rule authorizes traffic from resources associated with the ALB Security Group.

### Why Reference Another Security Group?

One of the important architectural decisions in this phase was to use Security Group references instead of individual IP addresses.

EC2 instances and Load Balancer network interfaces can change over time, particularly in environments using Auto Scaling.

Using individual IP addresses would make the infrastructure more difficult to maintain and could introduce unnecessary configuration changes.

Security Group references provide several advantages:

- Dynamic infrastructure compatibility.
- Simplified network access management.
- Reduced dependency on fixed IP addresses.
- Improved compatibility with Auto Scaling.
- More maintainable communication rules.

This approach allows infrastructure components to be replaced or scaled without manually updating the access rules for every new IP address.

### 🔄 Application Port Configuration Evolution

During the initial security configuration, the application Security Group was configured to accept HTTP traffic on port 80 from the Application Load Balancer.

However, during the subsequent application deployment, the SecureTrack Flask application was configured to listen on TCP port 5000.

This introduced an important configuration dependency between:

- The Flask application listening port.
- The Application Load Balancer Target Group port.
- The Target Group health check configuration.
- The application Security Group inbound rules.
- The Load Balancer Security Group outbound rules.

For the Flask deployment to operate correctly, the application Security Group must permit traffic from the ALB Security Group on TCP port 5000.

The corresponding Load Balancer outbound configuration must also permit this communication.

| Configuration Stage | Application Traffic Port |
| --- | --- |
| Initial Security Group Configuration | TCP 80 |
| Flask Application Deployment | TCP 5000 |

This distinction becomes particularly important during the Load Balancing phase, where I encountered and investigated application health check failures.

One of the key lessons from this experience was that network security configurations must remain aligned with the actual application deployment configuration.

The successful application traffic and target health validation will be presented in the subsequent implementation phases.

---

## 3️⃣ Step 3 — Database Security Group

### Securing the Data Layer

The database represents one of the most sensitive components of the SecureTrack infrastructure because it stores persistent application and cybersecurity incident information.

Unlike the public Load Balancer, the database should not receive requests directly from Internet users.

Its primary communication requirement is to accept authorized PostgreSQL connections from the application layer.

To establish this restriction, I created a dedicated Security Group named:

`securetrack-db-sg`

### Database Security Group Configuration

![SecureTrack Database Security Group](./screenshots/phase2-security/db-security-group.png)

The Database Security Group was configured with one inbound permission entry:

| Traffic Type | Protocol | Port | Authorized Source |
| --- | --- | --- | --- |
| PostgreSQL | TCP | 5432 | securetrack-app-sg |

The inbound rule explicitly references the Security Group associated with the application instances.

This establishes a controlled communication relationship between the application and database layers.

### Security Benefits

By using this configuration:

- Internet users cannot directly access PostgreSQL through this Security Group.
- The Application Load Balancer does not require direct database access.
- Application resources associated with the authorized Security Group can establish PostgreSQL connections.
- Unrelated resources are not granted database access by this rule.
- Database access remains independent of individual EC2 instance IP addresses.

This approach is particularly useful in an Auto Scaling environment because newly launched application instances can inherit the same Security Group configuration.

They do not require individual database firewall rules whenever application capacity changes.

Network authorization does not replace database authentication. The application must still provide valid database credentials to establish a PostgreSQL session.

---

## 📊 Security Group Communication Summary

The following table summarizes the initial Security Group configuration and the application port required by the later Flask deployment.

| Source | Destination | Protocol / Port | Purpose |
| --- | --- | --- | --- |
| Internet | ALB Security Group | TCP 80 | Public HTTP access |
| Internet | ALB Security Group | TCP 443 | Preparation for HTTPS access |
| ALB Security Group | Application Security Group | TCP 80 | Initial application routing configuration |
| ALB Security Group | Application Security Group | TCP 5000 | Required for subsequent Flask deployment |
| Application Security Group | Database Security Group | TCP 5432 | PostgreSQL connectivity |

The initial screenshots document the Security Groups at the time of their creation.

The application port configuration evolves during the later deployment and troubleshooting phases.

### Additional Security Considerations

AWS Security Groups are stateful.

This means that response traffic associated with an authorized connection is automatically permitted without requiring separate rules for the return traffic.

However, each newly initiated connection must still comply with the relevant inbound and outbound permissions.

The screenshots confirm the initial inbound rule configurations and the existence of outbound permission entries.

A further production hardening step would involve reviewing and restricting outbound permissions according to the actual communication requirements of each infrastructure layer.

---

## 4️⃣ Step 4 — IAM Role Configuration for EC2

### Moving Away from Permanent AWS Credentials

Network security controls determine how infrastructure components communicate, but they do not define which AWS service operations those components are authorized to perform.

Application instances may need to interact with services such as:

- AWS Systems Manager.
- AWS Secrets Manager.
- Other authorized AWS service endpoints.

Rather than embedding permanent AWS access keys directly within EC2 instances or application source code, I established an IAM role-based access model.

I created a dedicated IAM role named:

`securetrack-ec2-role`

The primary initial objective of this role was to allow EC2 instances to communicate with AWS Systems Manager for secure remote infrastructure administration.

### IAM Role Configuration

![SecureTrack EC2 IAM Role](./screenshots/phase2-security/iam-role-ec2.png)

The initial role configuration included the following AWS-managed policy:

`AmazonSSMManagedInstanceCore`

### IAM Configuration Summary

| Parameter | Configuration |
| --- | --- |
| IAM Role | securetrack-ec2-role |
| Intended Resource | Amazon EC2 |
| Initial Attached Policy | AmazonSSMManagedInstanceCore |
| Policy Type | AWS Managed Policy |
| Instance Profile | Created |
| Initial Purpose | AWS Systems Manager Connectivity |

### Why Use IAM Roles?

IAM roles provide temporary AWS credentials to authorized EC2 workloads through an instance profile.

This reduces the need to manually distribute permanent AWS access keys across application servers.

The benefits include:

- Reduced credential exposure.
- Centralized permission management.
- Temporary AWS credentials.
- Compatibility with automated instance provisioning.
- Improved operational security.
- Easier integration with EC2 Auto Scaling.

The IAM role can be included in the EC2 Launch Template so that subsequently launched application instances inherit the required permissions.

---

### 🔒 Secure Administration Through AWS Systems Manager

One of the important architectural decisions in SecureTrack was to avoid traditional publicly exposed SSH administration.

Instead, the project uses AWS Systems Manager Session Manager as the intended administrative access mechanism.

Session Manager provides a way to establish administrative sessions with managed EC2 instances without requiring inbound SSH access.

To establish this functionality, the infrastructure requires:

- An EC2 instance with a supported SSM Agent.
- An appropriate IAM instance role.
- Connectivity to the required Systems Manager service endpoints.
- Authorized administrator permissions.

The `AmazonSSMManagedInstanceCore` policy establishes the initial instance permissions required for Systems Manager core functionality.

This approach allows administrative access to be separated from public application traffic.

The later compute implementation phase will cover the application server configuration and operational access requirements.

---

### IAM Permissions and Least Privilege

The initial IAM screenshot shows the Systems Manager managed policy attached to the EC2 role.

However, Systems Manager permissions alone do not authorize the application to retrieve database credentials from AWS Secrets Manager.

For application-level secret retrieval, the workload also requires appropriate permissions, including:

`secretsmanager:GetSecretValue`

The intended least-privilege approach is to restrict this permission to the specific SecureTrack database secret rather than granting unrestricted access to all secrets within the AWS account.

An illustrative permission policy would be:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "secretsmanager:GetSecretValue",
      "Resource": "arn:aws:secretsmanager:us-east-1:<ACCOUNT_ID>:secret:securetrack-db-credentials-<SUFFIX>"
    }
  ]
}
```

This example represents the permission model required for application-level secret retrieval.

It is not a representation of the policy attached in the initial IAM screenshot.

This distinction is important because secure cloud architecture requires both network connectivity and explicit authorization to perform AWS API operations.

---

## 5️⃣ Step 5 - AWS Secrets Manager Configuration

### Centralizing Sensitive Database Credentials

Another important security requirement was the management of database credentials.

A traditional approach might involve storing a database username and password directly inside application configuration files.

However, this can introduce significant security risks, especially when application source code is maintained in a version control repository.

To address this requirement, I selected AWS Secrets Manager as the centralized credential management service.

I created a dedicated secret named:

`securetrack-db-credentials`

### Secrets Manager Configuration

![SecureTrack Database Credentials in AWS Secrets Manager](./screenshots/phase2-security/secrets-manager.png)

The AWS Management Console confirmed that the secret was successfully created.

### Secret Configuration Summary

| Parameter | Configuration |
| --- | --- |
| Secret Name | securetrack-db-credentials |
| AWS Region | us-east-1 |
| Purpose | SecureTrack Database Credentials |
| Encryption Key | aws/secretsmanager |
| Encryption Key Type | AWS Managed Key |
| Service | AWS Secrets Manager |

The secret was created specifically to centralize sensitive database connection information required by the SecureTrack application.

### Why AWS Secrets Manager?

Using a dedicated secret management service provides several architectural advantages:

- Centralized sensitive credential storage.
- Encryption of stored secrets.
- Integration with AWS IAM permissions.
- Reduced dependency on hardcoded credentials.
- Improved credential lifecycle management.
- Support for credential rotation when configured.
- Integration with AWS SDKs and service APIs.

This approach separates sensitive configuration information from the application source code.

---

### 🔄 Intended Application Credential Retrieval Workflow

The target credential retrieval workflow follows these steps:

1. An EC2 instance runs with its associated IAM role.
2. The Flask application requests the authorized database secret.
3. AWS validates the permissions of the requesting workload.
4. AWS Secrets Manager returns the secret if access is authorized.
5. The application uses the retrieved credentials to establish a PostgreSQL connection.
6. Sensitive credential values remain outside the public source code repository.

The intended architecture supports programmatic interaction with AWS Secrets Manager through an AWS SDK such as Boto3.

The integration requires appropriate IAM permissions and network connectivity to the Secrets Manager endpoint.

The initial screenshot confirms successful secret creation and its encryption configuration.

Runtime credential retrieval is a separate application integration step that must be validated during application deployment.

---

### Security and Credential Management Best Practices

The credential management strategy follows several important principles:

- Never commit database passwords to GitHub.
- Never include permanent AWS access keys in application source code.
- Restrict secret retrieval to authorized workloads.
- Avoid displaying secret values in application logs.
- Use IAM roles instead of permanent AWS credentials wherever possible.
- Consider automated credential rotation for production environments.
- Review and monitor access to sensitive information.

The public documentation of this project focuses on infrastructure configuration without intentionally exposing database passwords or secret values.

---

## 📊 Phase 2 - Security Infrastructure Summary

| Security Component | Quantity / Configuration | Purpose |
| --- | --- | --- |
| Dedicated Security Groups | 3 | Layer-specific network access control |
| ALB Inbound Rules | 2 | HTTP and HTTPS network access |
| Application Inbound Rules | 1 initially | ALB-to-application communication |
| Database Inbound Rules | 1 | Authorized PostgreSQL connectivity |
| IAM Role | securetrack-ec2-role | EC2 service authorization |
| Initial IAM Managed Policy | AmazonSSMManagedInstanceCore | Systems Manager connectivity |
| Instance Profile | 1 | IAM role association with EC2 |
| Database Secret | securetrack-db-credentials | Centralized credential management |
| Secrets Encryption | AWS Managed Key | Protection of stored secret values |
| Administrative Access Strategy | Session Manager | Management without public SSH |

---

## 🧠 Key Security Lessons

This phase reinforced several important cloud security principles.

### 1. Network Segmentation Is Not Sufficient

Private subnets reduce direct Internet exposure, but they do not automatically prevent communication between all resources inside a VPC.

Security Groups are essential for establishing controlled communication between infrastructure layers.

### 2. Security Group References Improve Maintainability

Referencing Security Groups instead of individual IP addresses improves compatibility with dynamic cloud infrastructure and EC2 Auto Scaling.

### 3. Security Configuration Must Match Application Configuration

The initial application Security Group used port 80, while the subsequent Flask deployment required port 5000.

This demonstrates the importance of maintaining consistency between application configuration, network permissions, Load Balancer routing, and health checks.

### 4. Network Access and AWS API Authorization Are Different

A workload may have network connectivity to an AWS service without having permission to perform operations against that service.

IAM permissions are required in addition to network connectivity.

### 5. Secret Creation Does Not Automatically Grant Access

Creating a secret in AWS Secrets Manager does not automatically authorize EC2 instances to retrieve it.

The application workload requires explicitly authorized access.

### 6. Secure Administrative Access Does Not Require Public SSH

AWS Systems Manager provides an alternative administrative access model that avoids exposing SSH ports to the public Internet when its prerequisites are satisfied.

---

## ✅ Phase 2 - Security Outcomes

At the end of this phase, I had established the initial security foundation of the SecureTrack infrastructure.

The implementation introduced:

- Three dedicated Security Groups.
- Controlled public web access.
- Security Group-based application access.
- Restricted PostgreSQL connectivity.
- An EC2 IAM role.
- An IAM instance profile.
- Systems Manager permissions.
- Centralized database secret storage.
- Encryption of stored database credentials.
- A foundation for least-privilege workload authorization.

These security components establish the access control model required for the subsequent database and compute implementation phases.

---

## ⭐ Skills Demonstrated in Phase 2

- AWS Cloud Security.
- Security Group Configuration.
- Network Access Control.
- Defense-in-Depth Architecture.
- Least Privilege Access Design.
- AWS IAM Role Configuration.
- EC2 Instance Profile Management.
- AWS Systems Manager Integration.
- AWS Secrets Manager Configuration.
- Secure Credential Management.
- Application Port and Connectivity Analysis.
- Infrastructure Security Documentation.

---

## 🔄 Transition to Phase 3 - Database

With the network infrastructure and initial security controls established, SecureTrack was ready for the deployment of its persistent data layer.

The database needed to operate independently from the application instances while remaining accessible only through the intended internal communication path.

The next phase therefore focused on deploying Amazon RDS PostgreSQL within the dedicated database network environment.

The objective was to establish a managed, isolated, and resilient database architecture capable of supporting the SecureTrack application.

---

# Phase 3 - Database: Deploying a Secure Managed PostgreSQL Data Layer

## 🗄️ Phase 3 Overview

After establishing the network and security foundations, the next step was to deploy the persistent data layer of the SecureTrack application.

A cybersecurity incident tracking application requires reliable storage for application information and incident records.

Unlike application instances, which can be replaced or scaled horizontally, the data layer must preserve persistent information independently of the compute infrastructure lifecycle.

I therefore selected Amazon Relational Database Service (Amazon RDS) with PostgreSQL as the database engine.

The objective was not simply to create a database instance, but to integrate a managed relational database into the existing Multi-AZ network and security architecture.

---

## 🎯 Database Objectives

The main objectives of this phase were:

- Deploy a managed PostgreSQL database using Amazon RDS.
- Separate persistent data storage from application compute resources.
- Establish a dedicated private database network environment.
- Configure a DB Subnet Group spanning two Availability Zones.
- Restrict database access to authorized application instances.
- Integrate database credential management with the existing security architecture.
- Establish the network foundation for RDS Multi-AZ deployment.
- Prepare the database for integration with the Python/Flask application.

---

## 1️⃣ Step 1 - Database Subnet Group Creation

### Establishing the Database Network Boundary

Before creating the RDS database instance, I needed to define the network locations available to the database service.

Amazon RDS uses a DB Subnet Group to determine the subnets in which database resources can be placed.

During the networking phase, I had already created two dedicated private database subnets in separate Availability Zones.

I therefore reused these subnets to establish a dedicated DB Subnet Group for SecureTrack.

The subnet group was named:

`securetrack-db-subnet-group`

### Database Subnet Group Configuration

![SecureTrack RDS Database Subnet Group](./screenshots/phase3-database/db-subnet-group.png)

The AWS Management Console confirmed the successful creation of the DB Subnet Group.

The configuration included two private database subnets distributed across two Availability Zones in the US East (N. Virginia) Region.

### DB Subnet Group Configuration Summary

| Parameter | Configuration |
| --- | --- |
| DB Subnet Group | securetrack-db-subnet-group |
| AWS Region | us-east-1 |
| Network Type | IPv4 |
| Number of Subnets | 2 |
| Number of Availability Zones | 2 |
| Network Placement | Dedicated Private Database Subnets |

### Database Subnet Distribution

| Subnet Name | Availability Zone | CIDR Block |
| --- | --- | --- |
| securetrack-private-db-subnet-a | us-east-1a | 10.0.21.0/24 |
| securetrack-private-db-subnet-b | us-east-1b | 10.0.22.0/24 |

This configuration confirms that the database network environment spans two separate Availability Zones.

Each database subnet uses a `/24` CIDR block and provides 251 assignable IPv4 addresses after AWS reserves five addresses.

The database network therefore provides a combined subnet address capacity of 502 assignable IPv4 addresses.

This capacity is shared with any resources allocated within those subnets and is not a measure of the number of database instances deployed.

### Why Use Dedicated Database Subnets?

Using dedicated database subnets establishes a clear separation between compute and data infrastructure.

This provides several benefits:

- Independent database network placement.
- Improved infrastructure organization.
- Separation from public application access.
- Support for database-specific routing.
- Compatibility with RDS Multi-AZ deployment requirements.
- Greater flexibility for future database infrastructure changes.

The DB Subnet Group provides Amazon RDS with the network placement options required for its deployment.

However, creating a subnet group across two Availability Zones does not, by itself, activate Multi-AZ database replication.

The database availability mode is configured separately at the RDS instance level.

---

## 2️⃣ Step 2 - Amazon RDS PostgreSQL Instance Deployment

### Selecting a Managed Database Service

For SecureTrack, I wanted to avoid tightly coupling the database lifecycle with individual application servers.

Installing PostgreSQL directly on an application EC2 instance would introduce additional operational responsibilities and create a dependency between application processing and persistent data storage.

Instead, I selected Amazon RDS to establish an independent managed database layer.

Amazon RDS provides managed capabilities for relational database infrastructure, including maintenance, monitoring, backups, recovery, and availability options, depending on the selected configuration.

I selected PostgreSQL as the database engine for the SecureTrack application.

The database instance was named:

`securetrack-rds-postgres`

### Amazon RDS Instance Deployment

![SecureTrack Amazon RDS PostgreSQL Instance](./screenshots/phase3-database/rds-instance.png)

The AWS Management Console confirmed that the database instance was successfully created and had reached the `Available` state.

### Verified RDS Instance Configuration

| Parameter | Configuration |
| --- | --- |
| DB Instance Identifier | securetrack-rds-postgres |
| Database Service | Amazon RDS |
| Database Engine | PostgreSQL |
| Instance Class | db.m7g.large |
| AWS Region | US East (N. Virginia) |
| Region Code | us-east-1 |
| Availability Zone Displayed | us-east-1b |
| Instance Role | Instance |
| Deployment Status | Available |
| CPU Utilization at Capture | 3.66% |
| Active Database Sessions at Capture | 0.00 |

The database instance class belongs to the AWS Graviton-based general-purpose RDS instance family.

Its selection provides a compute configuration suitable for demonstrating managed relational database deployment and integration.

The CPU utilization and database session values represent a point-in-time observation captured during the initial deployment.

They should not be interpreted as application load testing results or sustained production performance measurements.

### Deployment Validation

The successful creation and `Available` status confirm that the RDS database instance had been provisioned and was operational at the infrastructure service level.

Application-level connectivity, authentication, database queries, and workload behavior require separate validation during application deployment.

---

## 🔐 Database Security Architecture

The database deployment builds upon the security controls established during Phase 2.

The intended database security model combines:

- Dedicated private database subnets.
- Database-specific Security Group rules.
- PostgreSQL authentication.
- Centralized credential management.
- Controlled application-to-database communication.

The database Security Group created during the previous phase permits PostgreSQL traffic on TCP port 5432 from the application Security Group.

This allows authorized application resources to connect without introducing a direct public database access rule.

### Database Access Model

| Source | Database Access |
| --- | --- |
| Public Internet | Not authorized by the database Security Group |
| Application Load Balancer | No direct database access rule |
| Authorized Application Security Group | PostgreSQL TCP 5432 |
| Unrelated Infrastructure Resources | Not authorized by the configured inbound rule |

Database network accessibility must also be supported by the RDS public accessibility settings, subnet placement, routing configuration, and any other associated Security Groups.

The architectural objective is to maintain a database that is accessible through authorized internal application connections rather than through the public Internet.

---

## 🔄 Application-to-Database Integration Architecture

The SecureTrack application is designed to communicate with the PostgreSQL database through the internal VPC network.

The intended connection workflow is:

```text
Application Load Balancer
          |
          v
Private EC2 Instance
(Python / Flask)
          |
          | Retrieve Authorized Credentials
          +--------------------------+
          |                          |
          |                   AWS Secrets Manager
          |                          |
          |                          v
          |                  Database Credentials
          |
          | PostgreSQL - TCP 5432
          v
Amazon RDS PostgreSQL
```

When processing application operations that require persistent data, the application establishes a database connection using the appropriate database endpoint and authorized credentials.

AWS Secrets Manager provides the intended centralized credential storage mechanism, while Security Groups control the permitted network communication.

This architecture separates three important responsibilities:

| Responsibility | Component |
| --- | --- |
| Application Processing | Amazon EC2 / Flask |
| Credential Management | AWS Secrets Manager |
| Persistent Data Storage | Amazon RDS PostgreSQL |

The resulting architecture provides a foundation for independently managing application instances and persistent database resources.

---

## 🛡️ Database High Availability Strategy

High availability was an important consideration during the architectural design of SecureTrack.

The target architecture incorporates an Amazon RDS Multi-AZ DB instance deployment with a primary PostgreSQL database and a synchronized standby instance located in another Availability Zone.

The dedicated DB Subnet Group provides the network placement foundation required for this availability strategy.

### Target Multi-AZ Architecture

```text
           SecureTrack Application
                     |
                     v
              RDS DNS Endpoint
                     |
                     v
          +----------------------+
          | Primary PostgreSQL   |
          | Availability Zone A  |
          +----------------------+
                     |
                     | Synchronous Replication
                     |
          +----------------------+
          | Standby PostgreSQL   |
          | Availability Zone B  |
          +----------------------+
```

The Availability Zone assignments in this illustration represent the original architecture design.

The actual primary and standby placement can differ and may change following a failover.

### Multi-AZ Deployment Benefits

When enabled, the RDS Multi-AZ DB instance deployment model provides:

- A standby database instance in a separate Availability Zone.
- Synchronous replication between database instances.
- Managed automatic failover capabilities.
- Reduced dependency on a single database infrastructure location.
- Improved database-layer resilience.
- Reduced reliance on manual infrastructure recovery procedures.

The standby instance in this deployment model is intended for high availability rather than application read scaling.

### Expected Database Failover Workflow

If the primary database instance experiences an infrastructure failure under an enabled Multi-AZ configuration:

1. Amazon RDS detects the failure.
2. The standby database instance is promoted.
3. The RDS DNS endpoint is updated to direct connections to the new primary database.
4. The application reconnects to the database.
5. Database operations resume after the failover and reconnection process.

This mechanism is designed to improve service continuity.

It does not guarantee uninterrupted database connections or zero application downtime.

### Implementation and Validation Status

The available deployment screenshots confirm:

- A PostgreSQL RDS instance was successfully created.
- The database instance reached the `Available` state.
- The instance class was `db.m7g.large`.
- The displayed Availability Zone was `us-east-1b`.
- A dedicated DB Subnet Group was created across `us-east-1a` and `us-east-1b`.

The Multi-AZ deployment mode and standby instance configuration are not visible in the captured RDS instance summary.

Therefore, the primary-and-standby architecture is documented as the intended database high availability design, while the effective Multi-AZ setting requires confirmation from the RDS configuration details.

No database failover performance results are claimed without a dedicated recovery test.

---

## 💰 Database Cost Awareness

Deploying a managed relational database also introduced important financial considerations.

Unlike short-lived application deployment activities, an RDS database instance can continue generating charges while it remains provisioned.

Potential database-related costs include:

- Database instance running time.
- Allocated storage.
- Additional backup storage.
- Database snapshots.
- Multi-AZ standby infrastructure.
- Applicable data transfer charges.
- Monitoring and additional database features.

The `db.m7g.large` instance class used during the implementation also illustrates the importance of selecting database capacity according to actual workload requirements.

For a development or demonstration environment, a smaller compatible instance class may be more cost-effective.

For business-critical production environments, additional capacity and Multi-AZ deployment may be justified by availability and performance requirements.

This project reinforced the importance of evaluating database infrastructure decisions from both technical and financial perspectives.

Database cost observations and infrastructure cleanup considerations will be discussed in the final monitoring and cost management phase.

---

## 📊 Phase 3 - Database Infrastructure Summary

| Component | Implementation / Design |
| --- | --- |
| Database Service | Amazon RDS |
| Database Engine | PostgreSQL |
| Database Instance | securetrack-rds-postgres |
| Instance Class | db.m7g.large |
| Database Status at Capture | Available |
| AWS Region | us-east-1 |
| Instance AZ at Capture | us-east-1b |
| DB Subnet Group | securetrack-db-subnet-group |
| Dedicated Database Subnets | 2 |
| Subnet Group Availability Zones | us-east-1a and us-east-1b |
| Database Communication Port | TCP 5432 |
| Database Security Group | securetrack-db-sg |
| Credential Storage | AWS Secrets Manager |
| Target Availability Strategy | RDS Multi-AZ Primary and Standby |

---

## 🧠 Key Database Lessons

This phase reinforced several important database infrastructure principles.

### 1. Application and Database Lifecycles Should Be Independent

Application servers may be replaced, updated, or scaled.

Persistent application data must remain available independently of these compute infrastructure changes.

### 2. Managed Services Reduce Operational Complexity

Amazon RDS reduces the infrastructure administration responsibilities associated with operating relational databases directly on EC2 instances.

However, database configuration, application integration, query performance, security, and cost management remain important responsibilities.

### 3. Database Network Isolation Requires Multiple Controls

Dedicated database subnets provide network separation, while Security Groups, public accessibility settings, database authentication, and credential management define additional security boundaries.

### 4. Multi-AZ Subnet Groups and Multi-AZ Deployments Are Different

A DB Subnet Group spanning multiple Availability Zones provides the network foundation for resilient database placement.

Database replication and automatic failover require the appropriate Multi-AZ deployment configuration.

### 5. Infrastructure Availability Does Not Equal Application Validation

An RDS instance reaching the `Available` state confirms successful infrastructure provisioning.

Application connectivity and database operations must still be tested independently.

### 6. Database Capacity Must Align with Workload Requirements

Selecting a larger database instance does not automatically result in a better architecture.

Instance sizing should consider workload demand, performance requirements, availability requirements, and operational expenditure.

---

## ✅ Phase 3 — Database Outcomes

At the end of this phase, I had successfully established the initial managed database infrastructure required by SecureTrack.

The implementation included:

- A dedicated RDS DB Subnet Group.
- Two private database subnets across separate Availability Zones.
- A successfully provisioned Amazon RDS PostgreSQL database.
- A database instance in the `Available` state.
- A dedicated database Security Group.
- A centralized database credential storage mechanism.
- A controlled application-to-database connectivity design.
- A network foundation supporting Multi-AZ database deployment.

The data layer was now prepared for integration with the SecureTrack application.

---

## ⭐ Skills Demonstrated in Phase 3

- Amazon RDS Deployment.
- PostgreSQL Database Infrastructure.
- DB Subnet Group Configuration.
- Multi-AZ Database Architecture Design.
- Managed Database Service Integration.
- Database Network Isolation.
- Database Security Group Configuration.
- Database Credential Management.
- Application-to-Database Connectivity Design.
- Database High Availability Planning.
- AWS Instance Class Selection.
- Cloud Database Cost Awareness.
- Infrastructure Deployment Validation.
- Technical Documentation.

---

## 🔄 Transition to Phase 4 - Compute

With the networking, security, and database infrastructure established, the SecureTrack architecture now had the foundational components required to host its application.

However, the infrastructure did not yet provide an operational application processing layer.

The next challenge was to deploy the Python/Flask application on Amazon EC2, establish connectivity with PostgreSQL, configure secure administrative access, and prepare a reusable application server configuration.

Rather than simply launching a single EC2 instance, the objective was to establish a compute layer capable of supporting consistent instance provisioning and future horizontal scaling.

The next phase therefore focuses on:

- EC2 application server deployment.
- Python and Flask application configuration.
- Secure remote administration.
- Database connectivity.
- Application execution and validation.
- Amazon Machine Image creation.
- EC2 Launch Template configuration.

This marks the transition from building the foundational infrastructure to deploying the actual SecureTrack application.

---


# Phase 4 - Compute: From Private EC2 Provisioning to Functional Application Deployment

## 🖥️ Phase 4 Overview

After successfully establishing the Multi-AZ networking infrastructure, implementing the security controls, and deploying the Amazon RDS PostgreSQL database, the next challenge was to bring the SecureTrack application to life.

Until this point, the infrastructure consisted of interconnected AWS resources providing networking, security, identity management, credential storage, and persistent data storage.

However, creating infrastructure resources does not automatically result in a functional application.

I now needed to establish a compute environment capable of executing application business logic, communicating with the database, and processing application requests while respecting the security principles defined during the architecture design phase.

Rather than deploying a publicly accessible virtual machine, I implemented a private EC2 application server with secure administrative access, identity-based permissions, and controlled network connectivity.

This phase represents an important milestone in the SecureTrack project: the transition from infrastructure provisioning to a functional application environment.

It also establishes the foundation for the subsequent Load Balancing and Auto Scaling implementation.

---

## 🎯 Phase 4 Objectives

The main objectives of this phase were:

- Deploy an Amazon EC2 instance within a private application subnet.
- Prevent direct public Internet exposure of the application server.
- Associate the instance with a dedicated IAM role.
- Enforce IMDSv2 for secure instance metadata access.
- Establish secure administrative access using AWS Systems Manager Session Manager.
- Configure the Python application execution environment.
- Install and manage application dependencies.
- Deploy the SecureTrack Flask application.
- Establish secure connectivity with Amazon RDS PostgreSQL.
- Integrate database credential management.
- Validate application execution and database connectivity.
- Prepare a reusable application server configuration.
- Establish the foundation for Multi-AZ Load Balancing and Auto Scaling.

---

## 🏗️ Compute Architecture Overview

The compute layer represents the central processing component of the SecureTrack architecture.

It connects the presentation layer, responsible for receiving incoming requests, with the database layer, responsible for persistent data storage.

The application server executes the Python/Flask application and provides the processing environment required for cybersecurity incident tracking operations.

| Component | Technology | Responsibility |
| --- | --- | --- |
| Application Server | Amazon EC2 | Host and execute the application |
| Application Framework | Flask | Process application requests |
| Programming Language | Python | Application business logic |
| Database Integration | SQLAlchemy / Psycopg2 | Relational database interaction |
| Database Engine | PostgreSQL | Persistent application data |
| Network Placement | Private Application Subnet | Protect backend infrastructure |
| Network Security | Security Groups | Control authorized communications |
| Identity Management | AWS IAM | Authorize AWS service interactions |
| Remote Administration | AWS Systems Manager | Secure server administration |
| Credential Management | AWS Secrets Manager | Centralized sensitive credential storage |
| Instance Security | IMDSv2 | Strengthen instance metadata protection |
| Compute Standardization | Custom AMI | Reusable application server configuration |
| Instance Provisioning | EC2 Launch Template | Standardized instance deployment |

The initial application instance was deployed and configured independently before being used as the foundation for the scalable compute architecture.

---

## 1️⃣ Step 1 - Amazon EC2 Instance Deployment

### Creating the Initial Application Server

The first step was to provision an EC2 instance within the custom SecureTrack VPC.

Rather than relying on the default AWS network environment, I selected one of the dedicated private application subnets created during Phase 1.

This decision ensured that the compute infrastructure remained aligned with the network segmentation and security objectives established during the architecture design phase.

The instance was named:

`securetrack-ec2`

### EC2 Instance Creation

![SecureTrack Private EC2 Instance Deployment](./screenshots/phase4-compute/ec2-instance-created.png)

The AWS Management Console confirmed that the instance was successfully provisioned and had reached the `Running` state.

### EC2 Instance Configuration

| Parameter | Configuration |
| --- | --- |
| Instance Name | securetrack-ec2 |
| Instance Type | t3.micro |
| AWS Region | US East (N. Virginia) |
| Region Code | us-east-1 |
| Availability Zone | us-east-1a |
| Instance State | Running |
| VPC | securetrack-vpc |
| Subnet | securetrack-private-app-subnet-a |
| Subnet CIDR | 10.0.11.0/24 |
| Private IPv4 Address | 10.0.11.91 |
| Public IPv4 Address | None |
| Public DNS | None |
| Elastic IP Address | None |
| IAM Role | securetrack-ec2-role |
| Instance Metadata Service | IMDSv2 Required |
| Initial Auto Scaling Association | None |

The configuration confirms that the application server was successfully deployed within the intended private network environment without requiring a public IPv4 address.

At this stage, the instance operated independently before being integrated into the subsequent scalable application architecture.

---

### Why Amazon EC2?

I selected Amazon EC2 because it provides direct control over the underlying application execution environment.

This allowed me to work with the complete server deployment lifecycle, including:

- Operating system administration.
- Application runtime configuration.
- Dependency installation.
- Application process management.
- Network connectivity.
- Database integration.
- Security configuration.
- Infrastructure troubleshooting.
- Machine image preparation.

Although containerized and serverless deployment models provide alternative approaches, using EC2 during the initial implementation allowed me to work directly with the infrastructure supporting the application.

This experience also establishes a foundation for future containerization and automated infrastructure provisioning.

---

### Why a t3.micro Instance?

For the initial application deployment, I selected a `t3.micro` instance.

The T3 instance family provides burstable general-purpose compute capacity suitable for applications with relatively modest or variable resource requirements.

| Instance Characteristic | Specification |
| --- | --- |
| Instance Family | T3 |
| Instance Type | t3.micro |
| Virtual CPUs | 2 vCPUs |
| Memory | 1 GiB |
| Compute Model | Burstable General Purpose |
| Workload | SecureTrack Python / Flask Application |

Using a relatively small instance allowed me to deploy and validate the application while maintaining awareness of infrastructure expenditure.

For a larger production workload, instance sizing would need to consider:

- CPU utilization.
- Memory consumption.
- Concurrent application requests.
- Application response times.
- Database connection requirements.
- Expected workload patterns.

The selected instance configuration supported the functional demonstration environment.

It does not represent a capacity recommendation validated through large-scale production load testing.

---

## 2️⃣ Step 2 - Private Compute Infrastructure Configuration

### Maintaining Network Isolation

One of the fundamental security requirements of SecureTrack was to prevent direct Internet access to application servers.

To achieve this, the EC2 instance was deployed within:

`securetrack-private-app-subnet-a`

The instance received the following private IPv4 address:

`10.0.11.91`

The EC2 configuration confirms:

- No public IPv4 address.
- No public DNS hostname.
- No associated Elastic IP address.
- Deployment within the SecureTrack VPC.
- Deployment within a dedicated private application subnet.

This configuration preserves the separation between internet-facing infrastructure and backend application resources.

---

### Application Network Connectivity

Although the instance operates within a private subnet, the application server still requires communication with authorized infrastructure components and external services.

| Destination | Purpose | Connectivity Mechanism |
| --- | --- | --- |
| Application Load Balancer | Receive application requests | Internal VPC communication |
| Amazon RDS PostgreSQL | Persistent application data | Private network connectivity |
| AWS Systems Manager | Secure remote administration | AWS service endpoint connectivity |
| AWS Secrets Manager | Centralized credential management | AWS service endpoint connectivity |
| Software Repositories | Application dependency installation | NAT Gateway |
| External Services | Authorized outbound communication | NAT Gateway |

The networking infrastructure established during Phase 1 provides outbound connectivity through the NAT Gateway when required.

This allows private application resources to download dependencies and communicate with authorized external services without accepting unsolicited inbound Internet connections.

---

### Application Traffic Architecture

```text
                    Internet
                        |
                        v
              Application Load Balancer
                 (Public Subnets)
                        |
                        | TCP 5000
                        v
                Private EC2 Instance
                   Python / Flask
                        |
                        | TCP 5432
                        v
                Amazon RDS PostgreSQL
                 (Private DB Subnets)
```

The architecture illustrates the final application traffic flow following Load Balancer integration.

During the initial compute deployment, the EC2 instance was first configured and validated independently.

---

### Security Benefits of Private Compute

Deploying application instances within private subnets provides several architectural advantages:

- Reduced public network exposure.
- Separation between public access and application processing.
- Controlled application-to-database communication.
- Reduced administrative attack surface.
- Compatibility with centralized Load Balancing.
- Improved infrastructure maintainability.
- Consistent network placement for future Auto Scaling instances.
- Alignment with defense-in-depth security principles.

This approach ensures that application servers operate as protected backend resources rather than independently exposed public servers.

---

## 3️⃣ Step 3 - IAM Role Integration

### Establishing Secure AWS Service Access

During Phase 2, I created a dedicated IAM role named:

`securetrack-ec2-role`

The next step was to associate this role with the EC2 application instance.

The EC2 instance summary confirms that the IAM role was successfully associated with the instance.

[View the EC2 IAM Role Configuration](./screenshots/phase2-security/iam-role-ec2.png)

The initial IAM role included the following AWS-managed policy:

`AmazonSSMManagedInstanceCore`

This policy provides the core permissions required for communication between the EC2 instance and AWS Systems Manager.

### IAM Configuration Summary

| Parameter | Configuration |
| --- | --- |
| IAM Role | securetrack-ec2-role |
| Associated Resource | securetrack-ec2 |
| Initial Managed Policy | AmazonSSMManagedInstanceCore |
| Policy Type | AWS Managed Policy |
| Instance Profile | Associated |
| Credential Model | Temporary IAM Role Credentials |
| Initial Purpose | AWS Systems Manager Integration |

---

### Why Use IAM Roles?

Rather than manually distributing permanent AWS access keys across application servers, IAM roles provide an identity-based mechanism for accessing authorized AWS services.

This approach provides several advantages:

- Temporary AWS credentials.
- Centralized permission management.
- Reduced credential exposure.
- Improved infrastructure security.
- Simplified AWS service integration.
- Compatibility with automated instance provisioning.
- Consistent permission management across application servers.

When additional EC2 instances are introduced through Auto Scaling, the same IAM instance profile can be incorporated into the standardized Launch Template.

This allows newly launched instances to inherit the required permissions without manually configuring AWS access credentials on every server.

---

## 4️⃣ Step 4 - EC2 Instance Metadata Security

### Enforcing IMDSv2

An important security-related configuration visible in the EC2 instance summary is:

**IMDSv2: Required**

The EC2 Instance Metadata Service provides information about an instance and its execution environment.

Applications running on an EC2 instance can use this service to retrieve information such as:

- Instance identity.
- Instance metadata.
- Network configuration.
- Temporary IAM role credentials.

Because instance metadata can include security-sensitive information, controlling access to the metadata service is an important infrastructure hardening practice.

### IMDSv1 vs. IMDSv2

| Characteristic | IMDSv1 | IMDSv2 |
| --- | --- | --- |
| Access Model | Tokenless | Session Token-Based |
| Metadata Request | Direct Request | Token Required |
| Security Model | Legacy Access | Enhanced Metadata Protection |
| SecureTrack Configuration | Not Permitted | Required |

By requiring IMDSv2, the instance enforces a token-based metadata access mechanism.

This provides additional defense against certain credential exposure and Server-Side Request Forgery (SSRF) scenarios.

The configuration demonstrates that cloud security must extend beyond network segmentation and Security Group rules.

Instance-level configuration, credential delivery, and identity protection must also be considered.

IMDSv2 complements, rather than replaces, least-privilege IAM permissions and secure application configuration.

---

## 5️⃣ Step 5 - Secure Remote Administration Using AWS Systems Manager

### The Challenge of Managing Private EC2 Instances

After provisioning the EC2 instance, I needed to establish an administrative access mechanism without compromising the private network architecture.

A traditional approach would involve connecting through SSH.

However, assigning a public IP address or exposing administrative ports would introduce unnecessary network exposure.

The SecureTrack instance had no public IPv4 address, and the application Security Group was not designed to accept inbound SSH connections.

To address this requirement, I implemented AWS Systems Manager Session Manager.

Session Manager enables authorized administrators to establish interactive sessions with managed EC2 instances without requiring public IP addresses or inbound SSH access.

---

### Establishing Session Manager Connectivity

The infrastructure already provided several prerequisites for Systems Manager integration:

- A running EC2 instance.
- A private application subnet.
- An associated EC2 IAM role.
- The AmazonSSMManagedInstanceCore managed policy.
- Outbound connectivity to the required AWS service endpoints.

After establishing the necessary configuration, I successfully connected to the private application server through AWS Systems Manager Session Manager.

### Successful Session Manager Connection

![Successful AWS Systems Manager Session Manager Connection](./screenshots/phase4-compute/ssm-session-manager.png)

The screenshot demonstrates a successfully established interactive shell session connected to the `securetrack-ec2` instance.

This represented an important infrastructure validation milestone.

The application server could now be securely administered without requiring:

- A public IPv4 address.
- A publicly exposed SSH port.
- A traditional SSH key pair for the Session Manager shell.
- A dedicated bastion host.

I was therefore able to continue configuring the application environment while preserving the private infrastructure architecture.

---

### Session Manager Connectivity Architecture

```text
          Authorized Administrator
                      |
                      v
          AWS Management Console
                      |
                      v
          AWS Systems Manager
                      |
                      v
              Session Manager
                      |
           Secure Session Channel
                      |
                      v
             Private EC2 Instance
                  SSM Agent
                      |
                      v
              Interactive Shell
```

This administrative access model separates infrastructure management from public application traffic.

---

### Traditional SSH vs. Session Manager

| Characteristic | Traditional Direct SSH | AWS Session Manager |
| --- | --- | --- |
| Public IP for Direct Internet Access | Typically Required | Not Required |
| Inbound Administrative Port | TCP 22 | Not Required |
| SSH Key Pair | Commonly Required | Not Required for Standard Sessions |
| Access Authorization | SSH and OS Authentication | AWS IAM |
| Bastion Host | May Be Required | Not Required |
| Private Instance Administration | Requires a Private Access Path | Supported |
| Centralized Administration | Depends on Implementation | AWS Systems Manager |
| Session Logging | Additional Configuration | Supported When Configured |

### Operational Benefits

Implementing Session Manager provided several advantages:

- Secure administration of private application instances.
- Reduced administrative attack surface.
- Centralized identity-based authorization.
- Reduced dependency on additional administrative infrastructure.
- Improved compatibility with private cloud environments.
- Simplified remote infrastructure troubleshooting.
- Improved operational maintainability.

For future production hardening, this access model could be enhanced through restricted administrative IAM roles, session activity logging, multi-factor authentication, and Systems Manager VPC Interface Endpoints.

---

## 6️⃣ Step 6 - Python Application Environment and Dependency Installation

### Preparing the Application Runtime

Once secure access to the EC2 instance was established, the next step was to prepare the environment required to execute SecureTrack.

The application was developed using Python and Flask, with SQLAlchemy supporting database interactions and PostgreSQL providing persistent relational storage.

A functional application deployment requires more than copying source code onto a server.

The execution environment must include the correct runtime, application dependencies, database drivers, and configuration components.

I therefore configured the Python environment and installed the dependencies required by the SecureTrack application.

### Python Dependencies Installation

![SecureTrack Python Application Dependencies Successfully Installed](./screenshots/phase4-compute/python-dependencies-installed.png)

The terminal output documents the successful installation of the Python application dependencies.

This confirms that the private EC2 instance was able to obtain the required software packages and prepare the application execution environment.

---

### Application Dependencies

The following dependencies were identified in the installation output:

| Dependency | Version | Purpose |
| --- | --- | --- |
| Flask | 3.0.3 | Python Web Application Framework |
| Flask-SQLAlchemy | 3.1.1 | Flask Database Integration |
| SQLAlchemy | 2.0.30 | Object Relational Mapping |
| psycopg2-binary | 2.9.9 | PostgreSQL Database Adapter |
| Gunicorn | 22.0.0 | WSGI Application Server |
| python-dotenv | 1.0.1 | Environment-Based Configuration Management |

Additional supporting Python packages were installed as dependencies of these application components.

The successful installation of these packages established the runtime foundation required to execute SecureTrack.

---

### Why Dependency Management Matters

Managing application dependencies through a dedicated requirements file provides several operational benefits:

- Consistent application environments.
- Reproducible dependency installation.
- Reduced configuration inconsistencies.
- Simplified application deployment.
- Easier infrastructure troubleshooting.
- Compatibility with automated deployment workflows.
- Preparation for future containerization.

The application's dependency configuration also provides a foundation for integrating future CI/CD pipelines.

Rather than manually determining which packages are required for every deployment, the requirements file defines a standardized application dependency set.

This becomes particularly important when multiple application instances are introduced through Auto Scaling.

---

## 7️⃣ Step 7 - SecureTrack Application Deployment

### Bringing the Application to Life

With the Python execution environment prepared, I proceeded with the deployment of the SecureTrack application.

SecureTrack was developed as a cybersecurity incident tracking application designed to demonstrate how application logic and persistent data storage can operate within a distributed AWS infrastructure.

The application source code is maintained within the GitHub repository.

[View the SecureTrack Application Source Code](./app/)

### Application Structure

```text
app/
│
├── app.py
├── models.py
├── config.py
├── database.py
└── requirements.txt
```

### Application Components

| File | Responsibility |
| --- | --- |
| app.py | Main Flask Application and Request Handling |
| models.py | Application Data Models |
| config.py | Application Configuration Management |
| database.py | Database Connectivity and Interaction |
| requirements.txt | Python Application Dependencies |

This organization separates application responsibilities and provides a maintainable foundation for future development, deployment, and automation.

---

### Application Execution

After configuring the application environment and installing its dependencies, I started the Flask application on the private EC2 instance.

### SecureTrack Application Running on EC2

![SecureTrack Flask Application Running Successfully on Private EC2](./screenshots/phase4-compute/app-running-ec2.png)

The terminal output confirms that the Flask application successfully started within the private EC2 environment.

The application was configured to listen on TCP port:

`5000`

The application runtime was therefore established independently of the external Load Balancer.

This was an important milestone because the infrastructure was no longer limited to provisioned AWS resources.

It now included a running application process capable of receiving application requests.

---

### Application Network Binding

The Flask application was configured to listen on the available network interfaces rather than being restricted exclusively to the local loopback interface.

The application binding allows authorized infrastructure components to communicate with the application through the EC2 private network interface.

The application configuration can be summarized as follows:

| Parameter | Configuration |
| --- | --- |
| Application Framework | Flask |
| Application Language | Python |
| Application Listening Port | TCP 5000 |
| Network Binding | 0.0.0.0 |
| Infrastructure Placement | Private EC2 Instance |
| Public IPv4 Address | None |

Binding an application to `0.0.0.0` allows it to listen on the available network interfaces.

However, this does not automatically expose the application to the public Internet.

External reachability remains dependent on:

- Instance network placement.
- Public IP addressing.
- VPC route tables.
- Security Group rules.
- Network Access Control Lists.
- Load Balancer configuration.

This distinction demonstrates the importance of understanding application-level networking together with cloud infrastructure security.

---

### Application Port Configuration Evolution

During Phase 2, the initial Application Security Group was configured to accept HTTP traffic on TCP port 80 from the Load Balancer Security Group.

However, the SecureTrack Flask application was deployed on TCP port 5000.

The application deployment therefore introduced a configuration dependency between several infrastructure components.

| Infrastructure Component | Final Application Requirement |
| --- | --- |
| Flask Application | Listening on TCP 5000 |
| Application Security Group | Authorized TCP 5000 from the ALB |
| Load Balancer Target Group | HTTP on Port 5000 |
| Target Group Health Checks | Application-Compatible Port and Path |
| ALB Outbound Rules | Authorized Communication with Application Targets |
| PostgreSQL Database | TCP 5432 |

This configuration dependency became particularly important during the subsequent Load Balancing phase.

A mismatch between the application listening port, Security Group rules, and Target Group configuration can prevent a running application from receiving requests.

The challenges encountered during this integration and the troubleshooting process will be documented in Phase 5.

---

### Production Application Server Considerations

The initial deployment used Flask's built-in development server to validate the application environment.

This approach was appropriate for establishing application functionality and identifying infrastructure connectivity issues during the demonstration.

However, the Flask development server is not designed to serve as a production WSGI server.

The terminal output also shows that Flask debug mode was enabled during development validation.

For a hardened production deployment, the application server configuration should include:

- Gunicorn or another production-grade WSGI server.
- Disabled Flask debug mode.
- A managed systemd service or equivalent process supervisor.
- Automatic application process restart.
- Centralized application logging.
- Secure environment-based configuration.
- Appropriate worker and connection management.
- Application performance testing.

Gunicorn was successfully installed as part of the application dependency set.

Its installation establishes a foundation for this improvement, although the captured application execution uses the Flask development server.

Recognizing this distinction is important when transitioning from a functional cloud demonstration to a hardened production application.

---

## 8️⃣ Step 8 - Amazon RDS PostgreSQL Integration

### Connecting the Application and Data Layers

After establishing the application execution environment, the next objective was to connect SecureTrack with the managed PostgreSQL database deployed during Phase 3.

A functional application server alone does not satisfy the requirements of a complete 3-tier architecture.

The application must also be able to communicate with its persistent data layer.

Rather than coupling application data to the local EC2 instance, the SecureTrack architecture introduces Amazon RDS as an independent database service.

The database connectivity model relies on:

- Internal VPC routing.
- Dedicated private application subnets.
- Dedicated private database subnets.
- Application and database Security Groups.
- PostgreSQL authentication.
- Database connection configuration.
- Secure database communication.

---

### Database Connectivity Validation

![SecureTrack Successful PostgreSQL RDS Connection and Application Execution](./screenshots/phase4-compute/app-connected-rds.png)

The terminal output documents successful connectivity from the EC2 environment to the remote Amazon RDS PostgreSQL server.

The connection was established using the PostgreSQL command-line client.

The output also confirms the successful creation of the application database named:

`securetrack`

This was a major validation milestone because it demonstrated that the compute environment could communicate with the managed database through the configured private infrastructure.

---

### PostgreSQL Connection Details

The database connection output provides the following technical information:

| Parameter | Observed Configuration |
| --- | --- |
| Database Service | Amazon RDS |
| Database Engine | PostgreSQL |
| PostgreSQL Client Version | 15.16 |
| PostgreSQL Server Version | 15.7 |
| Application Database | securetrack |
| Database Port | TCP 5432 |
| Database Connection | Successful |
| Database Creation | Successful |
| Connection Encryption | TLS |
| TLS Version | TLS 1.2 |
| Application Listening Port | TCP 5000 |

The successful PostgreSQL connection confirms several important infrastructure capabilities:

- The database endpoint was reachable from the EC2 instance.
- Internal network routing supported database connectivity.
- The applicable Security Group rules permitted PostgreSQL communication.
- Database authentication was successful.
- An encrypted PostgreSQL connection was established.
- The application database could be created.

These results demonstrate that the application and database infrastructure were capable of communicating through the intended private network.

---

### Database Connection Architecture

```text
          Private EC2 Application Server
                  Python / Flask
                        |
                        v
              Database Configuration
                        |
                        v
               Internal VPC Network
                        |
                        | PostgreSQL TCP 5432
                        v
               Database Security Group
                        |
                        v
              Amazon RDS PostgreSQL
                        |
                        v
               securetrack Database
```

The database communication path remains within the VPC.

It does not require incoming database traffic from the public Internet.

---

### Database Security Configuration

| Parameter | Configuration |
| --- | --- |
| Database Identifier | securetrack-rds-postgres |
| Database Engine | PostgreSQL |
| Database Name | securetrack |
| Database Port | TCP 5432 |
| Application Security Group | securetrack-app-sg |
| Database Security Group | securetrack-db-sg |
| Network Communication | Internal VPC Connectivity |
| Credential Storage Service | AWS Secrets Manager |

[View the Database Security Group Configuration](./screenshots/phase2-security/db-security-group.png)

[View the Amazon RDS PostgreSQL Deployment](./screenshots/phase3-database/rds-instance.png)

The database Security Group restricts PostgreSQL access to authorized resources associated with the application Security Group.

This allows application instances to communicate with the database without creating individual network access rules for every EC2 instance.

The approach is particularly useful when additional application instances are introduced through Auto Scaling.

---

### Centralized Database Credential Management

During Phase 2, I created a dedicated AWS Secrets Manager secret named:

`securetrack-db-credentials`

[View the AWS Secrets Manager Configuration](./screenshots/phase2-security/secrets-manager.png)

The objective of this service integration is to separate sensitive database credentials from publicly accessible application source code.

The architecture supports secure programmatic credential retrieval through AWS service APIs and authorized IAM roles.

The intended runtime credential retrieval workflow is:

1. An application instance runs with an associated IAM role.
2. The workload requests the authorized database secret.
3. AWS evaluates the IAM permissions of the requesting workload.
4. Secrets Manager returns the secret when access is authorized.
5. The application establishes an authenticated database connection.
6. Sensitive information remains outside the public source code.

Implementing this workflow requires explicit secret retrieval permissions, appropriate AWS SDK integration, and secure application-side credential handling.

The documented screenshots confirm the creation of the database secret and the successful PostgreSQL connection.

The exact runtime secret retrieval mechanism is determined by the application's configuration and source code.

---

### Distinguishing Local Application Validation from RDS Integration

During the deployment process, application runtime validation and remote database connectivity were performed progressively.

This distinction is important because an application can initially operate with a local development database before being integrated with a managed PostgreSQL database.

The SecureTrack deployment demonstrates both:

- Successful execution of the Flask application on Amazon EC2.
- Successful authenticated and encrypted connectivity to Amazon RDS PostgreSQL.
- Successful creation of the SecureTrack database within the remote PostgreSQL environment.

The PostgreSQL terminal session provides direct evidence of database connectivity.

Application-level validation of the active database backend remains distinct from establishing a successful PostgreSQL client connection.

This progressive validation approach makes it easier to isolate infrastructure, authentication, database, and application configuration issues.

---

### Why Separating Compute and Database Infrastructure Matters

Separating application processing from persistent data storage provides several architectural benefits:

- Independent application and database lifecycles.
- Centralized persistent storage.
- Improved infrastructure maintainability.
- Reduced dependency on individual application servers.
- Compatibility with horizontal application scaling.
- Controlled database access.
- Simplified database administration.
- Improved infrastructure recovery options.

The application servers can subsequently be replaced or scaled without intentionally coupling persistent application data to an individual EC2 instance.

This separation is fundamental to the scalable infrastructure implemented in the following phases.

---

## 9️⃣ Step 9 - Infrastructure and Application Validation

### Moving Beyond Resource Provisioning

One of the most important lessons throughout this project was the distinction between infrastructure provisioning and application functionality.

An EC2 instance can be in the `Running` state while the hosted application remains unavailable.

Similarly, an Amazon RDS database can be in the `Available` state while application servers are unable to authenticate or connect.

Successful cloud engineering therefore requires validation at multiple infrastructure and application levels.

For SecureTrack, the validation process covered the following areas.

### Compute and Database Validation Results

| Validation Check | Result |
| --- | --- |
| EC2 Instance Provisioning | Successful |
| EC2 Instance State | Running |
| Custom VPC Placement | Confirmed |
| Private Application Subnet Placement | Confirmed |
| Public IPv4 Exposure | None |
| IAM Role Association | Confirmed |
| IMDSv2 Enforcement | Confirmed |
| Session Manager Connectivity | Successful |
| Interactive Administrative Access | Successful |
| Python Dependency Installation | Successful |
| Flask Application Execution | Successful |
| Application Port 5000 | Confirmed |
| PostgreSQL Client Connectivity | Successful |
| PostgreSQL Authentication | Successful |
| Encrypted Database Connection | TLS 1.2 |
| SecureTrack Database Creation | Successful |

These results demonstrate that the initial compute infrastructure, secure administration mechanism, application runtime, and remote database connectivity were successfully established.

The project subsequently progressed to external application delivery through the Load Balancer.

---

### Troubleshooting Methodology

During the implementation, I approached infrastructure troubleshooting progressively rather than treating every AWS resource as an independent component.

The validation approach considered:

1. EC2 instance availability.
2. IAM permissions.
3. Systems Manager connectivity.
4. Private subnet routing.
5. Software dependency availability.
6. Python execution environment.
7. Application process status.
8. Application listening port.
9. PostgreSQL endpoint reachability.
10. Database authentication.
11. Database connection encryption.
12. Application and infrastructure configuration consistency.

This approach helps identify the layer responsible for an operational issue before introducing unnecessary configuration changes.

The same troubleshooting methodology became particularly valuable during the subsequent Application Load Balancer health check investigation.

---

## 🔄 From Manual Application Deployment to Reusable Infrastructure

At this stage, the initial EC2 instance had been successfully configured and the SecureTrack application was running.

However, the infrastructure still depended on a manually configured application server.

This was not sufficient to satisfy the original high availability and scalability objectives.

Manually repeating the same deployment procedure for every additional EC2 instance would introduce several operational limitations:

- Repetitive application installation.
- Dependency inconsistencies.
- Increased deployment time.
- Greater risk of configuration errors.
- Difficult application server replacement.
- Inconsistent infrastructure environments.
- Increased operational maintenance.

To address these challenges, the next stage of the implementation introduced reusable application server configurations.

The architecture combines:

- A custom Amazon Machine Image.
- An EC2 Launch Template.
- An Application Load Balancer.
- An EC2 Auto Scaling Group.

---

### Compute Infrastructure Evolution

```text
          Initial Private EC2 Instance
                        |
                        v
              Secure Administration
                        |
                        v
          Python Dependency Installation
                        |
                        v
             Flask Application Deployment
                        |
                        v
            PostgreSQL Connectivity
                        |
                        v
              Functional Environment
                        |
                        v
           Custom Amazon Machine Image
                        |
                        v
               EC2 Launch Template
                        |
                        v
              EC2 Auto Scaling Group
                        |
              +---------+---------+
              |                   |
              v                   v
       EC2 Instance         EC2 Instance
       Availability         Availability
          Zone A               Zone B
```

This progression represents the transition from manually configured application infrastructure to standardized compute provisioning.

The detailed AMI creation, Launch Template configuration, and Auto Scaling implementation will be presented in Phase 6.

This approach establishes an important foundation for future DevOps automation and Infrastructure as Code.

---

## 📊 Phase 4 - Compute Infrastructure Summary

| Infrastructure Component | Implementation |
| --- | --- |
| Initial Application Instance | securetrack-ec2 |
| EC2 Instance Type | t3.micro |
| Virtual CPUs | 2 |
| Memory | 1 GiB |
| Network Placement | Private Application Subnet |
| Private IPv4 Address | 10.0.11.91 |
| Public IPv4 Address | None |
| IAM Role | securetrack-ec2-role |
| Instance Metadata Security | IMDSv2 Required |
| Administrative Access | AWS Systems Manager Session Manager |
| Application Language | Python |
| Application Framework | Flask 3.0.3 |
| Database ORM | SQLAlchemy 2.0.30 |
| PostgreSQL Adapter | psycopg2-binary 2.9.9 |
| WSGI Server Dependency | Gunicorn 22.0.0 |
| Application Port | TCP 5000 |
| Database Service | Amazon RDS |
| Database Engine | PostgreSQL 15.7 |
| Application Database | securetrack |
| Database Port | TCP 5432 |
| Observed Database Encryption | TLS 1.2 |
| Credential Management Service | AWS Secrets Manager |
| Application Execution | Successful |
| Remote Database Connectivity | Successful |
| Documentation Screenshots | 5 |

---

## 💰 Compute Cost Awareness

The compute implementation also introduced important infrastructure cost considerations.

Although the initial application instance used a relatively small `t3.micro` instance, EC2-related expenditure is not limited to instance running time.

Additional infrastructure costs can include:

- Amazon EBS volumes.
- EBS snapshots.
- Snapshots associated with custom AMIs.
- NAT Gateway connectivity.
- Data transfer.
- CPU credit charges where applicable.
- Monitoring and logging.
- Additional instances introduced through Auto Scaling.

Creating reusable Amazon Machine Images can also introduce storage dependencies that must be considered during infrastructure cleanup.

Stopping or terminating an EC2 instance does not necessarily remove every associated storage resource.

Retained EBS volumes and snapshots can continue generating charges independently of the original compute instance.

This reinforced the importance of managing the complete infrastructure lifecycle rather than focusing exclusively on compute instance costs.

The actual infrastructure cost observations and resource cleanup considerations will be discussed during Phase 7.

---

## 🧠 Key Compute Engineering Lessons

### 1. Private Instances Can Be Fully Administered

An EC2 instance does not need a public IPv4 address or an exposed SSH port to support remote administration.

AWS Systems Manager Session Manager provides a secure alternative when the required permissions, agent configuration, and network connectivity are available.

---

### 2. IAM Roles Simplify AWS Service Integration

Associating an IAM role with an EC2 instance provides an identity-based mechanism for interacting with authorized AWS services.

This reduces dependency on permanent AWS access credentials and improves compatibility with automated instance provisioning.

---

### 3. Infrastructure Security Extends Beyond Networking

Network segmentation and Security Groups are important, but they are not sufficient on their own.

The enforcement of IMDSv2 demonstrates the importance of protecting instance metadata and temporary credential delivery mechanisms.

---

### 4. Dependency Management Is Essential for Reproducibility

A working application environment depends on more than source code.

Application dependencies, runtime configuration, and database adapters must remain consistent across deployments.

Using a requirements file establishes a foundation for repeatable application provisioning and future CI/CD automation.

---

### 5. Application Availability Is Different from Infrastructure Availability

A running EC2 instance does not automatically indicate that the hosted application is operational.

Application processes, listening ports, dependencies, and backend service communication must be validated independently.

---

### 6. Application and Network Configurations Must Remain Aligned

The Flask listening port, Security Group rules, Load Balancer Target Group configuration, and health checks must remain consistent.

The transition from the initial HTTP port 80 configuration to the Flask application port 5000 highlighted this important infrastructure dependency.

---

### 7. Database Connectivity Requires Multiple Infrastructure Layers

Successful PostgreSQL connectivity depends on:

- Network routing.
- Security Group authorization.
- Database endpoint accessibility.
- Database authentication.
- Client configuration.
- Encryption settings.

The successful encrypted connection to Amazon RDS demonstrates how these infrastructure components must work together.

---

### 8. Development Validation and Production Readiness Are Different

Successfully running a Flask application is an important deployment milestone.

However, a hardened production deployment requires additional controls, including a production-grade application server, disabled debug mode, managed application processes, secure configuration, and operational monitoring.

Recognizing these differences is an important part of professional cloud engineering.

---

### 9. Standardization Is the Foundation of Scalability

A manually configured server can provide a functional application environment.

Reusable machine images, Launch Templates, and automated instance provisioning provide a more consistent foundation for scalable infrastructure.

---

### 10. Cloud Engineering Requires End-to-End Validation

Successful cloud deployments require more than creating individual AWS resources.

The complete infrastructure must be evaluated as an integrated system, including networking, security, compute, application execution, and database communication.

---

## ✅ Phase 4 - Compute Outcomes

At the end of this phase, I had successfully established a functional private compute environment for the SecureTrack application.

The implementation achieved the following milestones:

- ✅ Successful Amazon EC2 instance provisioning.
- ✅ Deployment within a dedicated private application subnet.
- ✅ Operation without a public IPv4 address.
- ✅ Successful IAM role association.
- ✅ Mandatory IMDSv2 configuration.
- ✅ Successful AWS Systems Manager integration.
- ✅ Secure interactive administrative access.
- ✅ Successful Python application environment configuration.
- ✅ Successful installation of application dependencies.
- ✅ Successful Flask application execution.
- ✅ Application listening on TCP port 5000.
- ✅ Successful connectivity to Amazon RDS PostgreSQL.
- ✅ Successful PostgreSQL authentication.
- ✅ Encrypted database communication using TLS 1.2.
- ✅ Successful creation of the SecureTrack database.
- ✅ Preparation for reusable application server provisioning.
- ✅ Foundation for Multi-AZ Load Balancing and Auto Scaling.

This phase transformed the previously established infrastructure foundations into a functional application execution environment.

SecureTrack was no longer limited to architectural diagrams and independently provisioned AWS resources.

The application was running within the private EC2 infrastructure, and connectivity to the managed PostgreSQL database had been successfully established.

The infrastructure was now ready for controlled external application delivery and horizontal scaling.

---

## ⭐ Skills Demonstrated in Phase 4

- Amazon EC2 Deployment and Administration.
- AWS Cloud Infrastructure Engineering.
- Linux Server Administration.
- Private Compute Architecture.
- EC2 Instance Configuration.
- Compute Instance Selection.
- AWS IAM Role Integration.
- EC2 Instance Profile Management.
- IMDSv2 Security Configuration.
- AWS Systems Manager Integration.
- Session Manager Administration.
- Secure Remote Infrastructure Management.
- Python Application Deployment.
- Flask Application Configuration.
- Python Dependency Management.
- SQLAlchemy Integration.
- PostgreSQL Database Connectivity.
- Amazon RDS Integration.
- Encrypted Database Communication.
- Application Runtime Validation.
- Cloud Infrastructure Troubleshooting.
- Application Port Configuration.
- Reusable Infrastructure Design.
- Compute Cost Awareness.
- Infrastructure Lifecycle Management.
- Technical Documentation.

---

## 🔄 Transition to Phase 5 Load Balancing

With the SecureTrack application successfully running within the private EC2 infrastructure and PostgreSQL connectivity established, the next challenge was to make the application accessible to external users without compromising infrastructure security.

The application server was intentionally deployed inside a private subnet and did not have a public IPv4 address.

This configuration provided network isolation, but external users still required a controlled entry point to access the application.

Furthermore, relying on a single application instance would not satisfy the high availability and scalability objectives established during Phase 0.

To address these requirements, I introduced an internet-facing Application Load Balancer.

The next phase focuses on:

- Creating a dedicated Application Load Balancer.
- Establishing controlled public application access.
- Creating and configuring a Target Group.
- Forwarding traffic to private EC2 instances.
- Configuring application health checks.
- Investigating unhealthy application targets.
- Identifying and resolving connectivity issues.
- Validating successful HTTP responses.
- Accessing the SecureTrack dashboard through the Load Balancer.
- Establishing the foundation for Multi-AZ Auto Scaling.

This marks the transition from a functional private application server to a controlled and scalable application delivery architecture.

---


# Phase 5 - Load Balancing: From Private Application Deployment to Successful Public Access

## ⚖️ Phase 5 Overview

After successfully deploying the SecureTrack application within a private EC2 environment, establishing secure administrative access, and validating connectivity to Amazon RDS PostgreSQL, the next challenge was to make the application accessible to external users.

The application server was intentionally deployed without a public IPv4 address and within a dedicated private application subnet.

Although this configuration reduced direct Internet exposure, it also meant that external users could not access the application directly.

I needed to introduce a centralized entry point capable of receiving incoming requests, forwarding traffic to private application instances, monitoring application health, and supporting the future distribution of traffic across multiple Availability Zones.

To address these requirements, I implemented an internet-facing Application Load Balancer using AWS Elastic Load Balancing.

However, the deployment was not immediately successful.

During the initial integration, the application target failed its health checks and was classified as `Unhealthy`.

This introduced a real infrastructure troubleshooting challenge involving application execution, network communication, Security Group rules, and Load Balancer configuration.

After investigating the communication path and resolving the connectivity issue, I successfully obtained healthy application targets and accessed the SecureTrack dashboard through the Application Load Balancer.

This phase represents the transition from a functional private application server to a publicly accessible and scalable application delivery architecture.

---

## 🎯 Phase 5 Objectives

The main objectives of this phase were:

- Deploy an internet-facing Application Load Balancer.
- Distribute the Load Balancer across two Availability Zones.
- Establish a centralized public application entry point.
- Maintain private network placement for EC2 application instances.
- Create a dedicated application Target Group.
- Configure application traffic forwarding on TCP port 5000.
- Configure application health monitoring.
- Investigate and resolve unhealthy target conditions.
- Validate successful HTTP communication.
- Access the SecureTrack application through the ALB DNS endpoint.
- Prepare the infrastructure for EC2 Auto Scaling integration.
- Establish the foundation for highly available application delivery.

---

## 🏗️ Load Balancing Architecture Overview

The Application Load Balancer represents the presentation layer of the SecureTrack 3-tier architecture.

Instead of allowing users to communicate directly with application instances, the Load Balancer receives incoming HTTP requests and forwards them to registered backend application targets.

The architecture separates public application access from private application processing.

```text
                       Internet Users
                              |
                              | HTTP : 80
                              v
                    Application Load Balancer
                        securetrack-alb
                              |
                 +------------+------------+
                 |                         |
          Public Subnet A           Public Subnet B
            us-east-1a                us-east-1b
                 |                         |
                 +------------+------------+
                              |
                              v
                         Target Group
                        securetrack-tg
                              |
                              | HTTP : 5000
                              v
                     Private EC2 Instances
                         Python / Flask
                              |
                              | PostgreSQL : 5432
                              v
                      Amazon RDS PostgreSQL
```

The diagram represents the overall application delivery architecture, including the database layer established during the previous phases and the multiple application instances introduced during Phase 6.

The initial Load Balancer validation was performed using a single registered EC2 application instance.

---

### Infrastructure Components

| Component | Technology | Responsibility |
| --- | --- | --- |
| Public Entry Point | Application Load Balancer | Receive incoming application requests |
| Traffic Routing | ALB Listener | Forward requests according to configured rules |
| Backend Registration | Target Group | Manage application targets |
| Application Servers | Amazon EC2 | Execute SecureTrack application logic |
| Application Framework | Python / Flask | Process HTTP requests |
| Application Health Monitoring | ALB Health Checks | Determine target health |
| Network Security | AWS Security Groups | Control authorized traffic |
| Persistent Data Layer | Amazon RDS PostgreSQL | Provide managed relational storage |
| Compute Scalability | EC2 Auto Scaling | Manage application instance capacity |

---

## 1️⃣ Step 1 - Creating the Application Target Group

### Establishing the Backend Traffic Destination

Before deploying the Application Load Balancer, I first needed to define the destination to which incoming application traffic would be forwarded.

AWS Application Load Balancers use Target Groups to organize backend resources and determine how requests are routed to registered targets.

A Target Group also defines the protocol, application port, and health check configuration used to monitor backend application availability.

I created a dedicated Target Group named:

`securetrack-tg`

Because the SecureTrack Flask application was listening on TCP port 5000, the Target Group was configured to forward HTTP traffic on the same port.

### Target Group Creation

![SecureTrack Application Target Group Creation](./screenshots/phase5-load-balancing/target-group-created.png)

The screenshot confirms the creation of the Target Group and the registration of the initial application target.

At this stage, the Target Group was not yet associated with a Load Balancer.

The registered instance therefore appeared in the `Unused` state.

---

### Target Group Configuration

| Parameter | Configuration |
| --- | --- |
| Target Group Name | securetrack-tg |
| Target Type | Instance |
| Protocol | HTTP |
| Application Port | 5000 |
| Protocol Version | HTTP/1.1 |
| IP Address Type | IPv4 |
| VPC | securetrack-vpc |
| Initial Registered Targets | 1 |
| Initial Load Balancer Association | None |
| Initial Target Status | Unused |

The Target Group was created within the same VPC as the private application instance.

This allows the Load Balancer to communicate with application targets through their private network interfaces rather than requiring public IP addresses on the EC2 instances.

---

### Understanding the Initial Unused Target State

One important observation during this stage was that registering an EC2 instance in a Target Group does not automatically make it available for application traffic.

The initial target appeared as `Unused` because the Target Group had not yet been associated with an active Load Balancer listener.

This is different from an `Unhealthy` target.

| Target Status | Meaning |
| --- | --- |
| Initial | Target registration or initial health checking is in progress |
| Unused | Target is not currently available for routing, for example because the Target Group is not associated with a listener |
| Healthy | Target has satisfied the configured health check requirements |
| Unhealthy | Target has failed the configured health check requirements |
| Draining | Target is being deregistered and existing requests are being completed |

Understanding these states is essential when troubleshooting Load Balancer integrations.

The next step was therefore to create the Application Load Balancer and associate it with the Target Group.

---

## 2️⃣ Step 2 - Application Load Balancer Deployment

### Establishing the Public Presentation Layer

With the Target Group created, I proceeded with the deployment of the Application Load Balancer.

The Load Balancer was designed to serve as the centralized public entry point for the SecureTrack application.

Rather than exposing the private EC2 application instance directly, I deployed an internet-facing Application Load Balancer across the two public subnets created during Phase 1.

The Load Balancer was named:

`securetrack-alb`

### Application Load Balancer Creation

![SecureTrack Multi-AZ Application Load Balancer Successfully Created](./screenshots/phase5-load-balancing/alb-created.png)

The AWS Management Console confirmed that the Application Load Balancer was successfully created and had reached the `Active` state.

The deployment spans two Availability Zones within the US East (N. Virginia) Region.

---

### Application Load Balancer Configuration

| Parameter | Configuration |
| --- | --- |
| Load Balancer Name | securetrack-alb |
| Load Balancer Type | Application |
| Scheme | Internet-facing |
| AWS Region | US East (N. Virginia) |
| Region Code | us-east-1 |
| IP Address Type | IPv4 |
| VPC | securetrack-vpc |
| Availability Zone 1 | us-east-1a |
| Availability Zone 2 | us-east-1b |
| Network Placement | Public Subnets |
| Status | Active |
| Associated Target Group | securetrack-tg |

This configuration establishes a managed public application entry point distributed across two Availability Zones.

---

### Why an Application Load Balancer?

AWS provides several Load Balancer types designed for different application and networking requirements.

For SecureTrack, I selected an Application Load Balancer because the application communicates through HTTP and is implemented using the Flask web application framework.

Application Load Balancers operate at Layer 7 of the OSI model, making them suitable for HTTP and HTTPS application traffic.

| Load Balancer Type | OSI Layer | Primary Use Case |
| --- | --- | --- |
| Application Load Balancer | Layer 7 | HTTP and HTTPS applications |
| Network Load Balancer | Layer 4 | TCP, UDP and TLS workloads |
| Gateway Load Balancer | Layer 3 | Network and security virtual appliances |

The Application Load Balancer was the most appropriate choice for the SecureTrack web application because it supports:

- HTTP and HTTPS listeners.
- Application-level traffic routing.
- Health monitoring of backend application targets.
- Integration with EC2 Auto Scaling.
- Multi-AZ deployments.
- Host-based routing.
- Path-based routing.
- Integration with AWS Certificate Manager.
- Integration with AWS WAF.
- CloudWatch monitoring.

Not all of these capabilities were required during the initial implementation.

However, selecting an Application Load Balancer provides a flexible foundation for future application architecture improvements.

---

### Multi-AZ Load Balancer Architecture

The Load Balancer was deployed across two public subnets.

| Availability Zone | Associated Public Subnet | CIDR Block |
| --- | --- | --- |
| us-east-1a | securetrack-public-subnet-a | 10.0.1.0/24 |
| us-east-1b | securetrack-public-subnet-b | 10.0.2.0/24 |

This deployment reduces dependency on a single Availability Zone at the presentation layer.

The Load Balancer can distribute incoming requests to healthy registered targets across the enabled Availability Zones.

However, deploying the Load Balancer across two Availability Zones does not independently guarantee complete application high availability.

The application layer must also contain healthy compute resources distributed across those Availability Zones.

This requirement is addressed through the Auto Scaling implementation in Phase 6.

---

## 3️⃣ Step 3 - Listener and Traffic Routing Configuration

### Connecting Public Requests to Private Application Targets

After creating the Application Load Balancer, I configured its listener to receive incoming application traffic.

An ALB listener defines the protocol and port on which the Load Balancer accepts incoming requests.

Listener rules determine the action performed when a request is received.

For the initial SecureTrack deployment, I configured an HTTP listener on TCP port 80.

The default listener action forwards incoming requests to the previously created Target Group.

### ALB Listener Configuration

![SecureTrack ALB HTTP Listener and Target Group Forwarding Configuration](./screenshots/phase5-load-balancing/alb-listener-configuration.png)

The screenshot confirms that the Load Balancer listener was configured to receive HTTP requests on port 80 and forward traffic to `securetrack-tg`.

---

### Listener Configuration Summary

| Parameter | Configuration |
| --- | --- |
| Listener Protocol | HTTP |
| Listener Port | 80 |
| Default Action | Forward to Target Group |
| Target Group | securetrack-tg |
| Forwarding Weight | 100% |
| Target Group Protocol | HTTP |
| Target Group Port | 5000 |
| Target Group Stickiness | Off |
| SSL/TLS Certificate | Not Configured at This Stage |

---

### Public Port vs. Application Port

An important architectural characteristic of this implementation is that the public-facing listener port differs from the backend application port.

The Application Load Balancer receives public HTTP requests on port 80.

It then establishes a connection to a registered application target on port 5000.

```text
Internet User
      |
      | HTTP : 80
      v
Application Load Balancer
      |
      | Listener Forwarding Rule
      v
Target Group
      |
      | HTTP : 5000
      v
Private EC2 Instance
      |
      v
Flask Application
```

This configuration allows external users to access the application through a standard HTTP endpoint without directly accessing the Flask application port.

The backend application port remains protected within the private infrastructure environment.

---

### Security Group Integration

The Load Balancer and application instances rely on the Security Group architecture established during Phase 2.

| Source | Destination | Required Port | Purpose |
| --- | --- | --- | --- |
| Internet Users | ALB Security Group | TCP 80 | Public HTTP Access |
| Internet Users | ALB Security Group | TCP 443 | Reserved for Future HTTPS Integration |
| ALB Security Group | Application Security Group | TCP 5000 | Application Traffic |
| Application Security Group | Database Security Group | TCP 5432 | PostgreSQL Connectivity |

The communication model is based on controlled access between architectural layers.

The application instances do not require publicly accessible IPv4 addresses, and PostgreSQL does not require a direct public access rule.

The Security Groups must remain aligned with the actual application listening ports and Load Balancer routing configuration.

This dependency became particularly important during the next stage of the deployment.

---

## 4️⃣ Step 4 - Application Health Checks

### Understanding Backend Application Availability

Creating an Application Load Balancer and registering an application target does not automatically guarantee successful application delivery.

The Load Balancer must determine whether its registered targets are capable of receiving and processing application traffic.

To achieve this, AWS Application Load Balancers perform periodic health checks against their registered targets.

These checks provide an application-level availability mechanism that operates independently of the EC2 instance status.

An EC2 instance can be running while the application process hosted on that instance is stopped, incorrectly configured, or unable to respond to requests.

This distinction became particularly important during the SecureTrack deployment.

---

### Application Health Check Communication

```text
Application Load Balancer
             |
             | Periodic HTTP Health Check
             v
      Registered EC2 Target
             |
             v
       Flask Application
             |
             | HTTP Response
             v
Application Load Balancer
             |
             v
      Target Health Evaluation
```

The Load Balancer evaluates the responses according to its configured health check requirements.

For a healthy application target, the application must respond within the permitted timeout and return a response matching the configured success criteria.

A successful EC2 infrastructure status check alone does not establish that these application-level requirements have been satisfied.

---

## 5️⃣ Step 5 - Troubleshooting Initial Target Health Check Failures

### Encountering the First Application Delivery Issue

After associating the Target Group with the Application Load Balancer, I expected the registered application instance to become healthy.

However, the initial health check results indicated that the application target was unavailable from the Load Balancer's perspective.

Although the underlying EC2 instance was running, the Target Group classified the registered application instance as `Unhealthy`.

### Initial Unhealthy Target Overview

![SecureTrack Target Group Showing an Unhealthy Application Target](./screenshots/phase5-load-balancing/target-unhealthy-overview.png)

The Target Group displayed the following results:

| Health Indicator | Initial Result |
| --- | --- |
| Total Registered Targets | 1 |
| Healthy Targets | 0 |
| Unhealthy Targets | 1 |
| Unused Targets | 0 |
| Target Group Protocol | HTTP |
| Target Group Port | 5000 |
| Load Balancer Association | securetrack-alb |

This was an important troubleshooting milestone.

The Load Balancer and Target Group had been successfully created, but the backend application was not satisfying the health check requirements.

---

### Investigating the Target Health Status

I then examined the registered target details to identify the affected application instance.

### Detailed Health Check Failure

![SecureTrack Application Target Health Check Failure Details](./screenshots/phase5-load-balancing/target-health-check-failed.png)

The registered instance was identified as:

`securetrack-ec2`

The Target Group reported the following health status:

`Unhealthy`

With the health status details:

`Health checks failed`

The target was registered on TCP port 5000 within Availability Zone `us-east-1a`.

---

### Why This Issue Was Important

This issue demonstrated that infrastructure provisioning and application availability are separate concepts.

The EC2 instance itself was operational.

The Application Load Balancer was active.

The Target Group was correctly associated with the Load Balancer.

However, the application delivery path was not yet functioning as expected.

| Infrastructure Component | Observed Status |
| --- | --- |
| EC2 Instance | Running |
| Application Load Balancer | Active |
| Target Group | Created and Associated |
| Application Target Health | Unhealthy |
| Health Check Result | Failed |

The problem therefore required investigation beyond the individual resource status indicators.

Rather than immediately recreating infrastructure resources, I focused on the communication dependencies between the Load Balancer and the application server.

---

## 6️⃣ Step 6 - Diagnostic and Troubleshooting Methodology

### Following the Complete Communication Path

To investigate the unhealthy target condition, I focused on the relationship between the application runtime and its supporting infrastructure.

The relevant communication path was:

```text
ALB Listener
     |
     v
ALB Outbound Security Rules
     |
     v
VPC Network Connectivity
     |
     v
Application Security Group
     |
     v
EC2 Application Instance
     |
     v
Flask Listening Port
     |
     v
Application HTTP Response
```

An interruption or configuration mismatch at any of these stages can prevent the Load Balancer from obtaining a successful health check response.

---

### Investigation Area 1 - Application Process Availability

The first important requirement was to establish whether the Flask application process was running on the EC2 instance.

A registered EC2 target cannot successfully process HTTP health checks if the application process is not listening on the required port.

Using the secure administrative access established during Phase 4, I was able to inspect and work directly within the private application environment.

AWS Systems Manager Session Manager allowed this investigation to be performed without exposing an additional administrative port.

---

### Investigation Area 2 - Application Listening Port

During the initial Security Group configuration, the application layer had been configured to accept HTTP traffic on TCP port 80.

However, the actual Flask application was configured to listen on TCP port 5000.

This created an important configuration dependency.

| Component | Initial or Required Configuration |
| --- | --- |
| Public ALB Listener | TCP 80 |
| Target Group | TCP 5000 |
| Flask Application | TCP 5000 |
| Initial Application Security Group | TCP 80 |
| Required Backend Security Rule | TCP 5000 from the ALB Security Group |

For successful communication, the application listening port, registered target port, and permitted network traffic must remain consistent.

The initial Security Group configuration documented during Phase 2 highlighted a potential source of connectivity failure.

The final working deployment required the application traffic path to permit HTTP communication on TCP port 5000.

Although the available screenshots document the initial port mismatch and the subsequent recovery, they do not isolate a single configuration change as the sole root cause of the health check failure.

---

### Investigation Area 3 - Application Network Binding

Another important consideration was the network interface on which the application was listening.

If a Flask application listens exclusively on the loopback interface, it cannot directly receive requests from the Application Load Balancer through the instance's private network interface.

The SecureTrack application was configured to listen on:

`0.0.0.0:5000`

This configuration enables the application to accept connections through the instance's available network interfaces, subject to the applicable network and security controls.

The private EC2 instance was therefore able to receive authorized application requests without requiring a public IPv4 address.

---

### Investigation Area 4 - Health Check Configuration

The health check configuration must also remain compatible with the deployed application.

The relevant configuration areas include:

- Health check protocol.
- Health check port.
- Health check request path.
- Expected HTTP response codes.
- Health check timeout.
- Health check interval.
- Healthy and unhealthy thresholds.

A health check request must reach an application endpoint capable of returning an acceptable response.

Incorrect paths, unreachable ports, application errors, or incompatible response expectations can all result in failed health checks.

For SecureTrack, successful HTTP responses were subsequently observed against the application's root endpoint.

The exact health check thresholds and timeout values are not included in the available screenshots.

---

### Investigation Area 5 - Security Group Communication

The Application Load Balancer must be permitted to establish a connection with the application target.

This requires compatible network permissions on both sides of the communication path:

- ALB outbound access to the application target.
- Application Security Group inbound access from the ALB Security Group.
- Communication on the correct application port.
- Compatible VPC routing and network ACL configuration.

The important requirement was to restore application communication without unnecessarily opening the application instance to unrestricted Internet traffic.

The troubleshooting process therefore remained aligned with the original security architecture.

---

### Troubleshooting Checklist

| Validation Area | Expected Configuration |
| --- | --- |
| EC2 Instance | Running |
| Flask Process | Operational |
| Application Binding | 0.0.0.0 |
| Application Port | TCP 5000 |
| ALB Listener | HTTP 80 |
| Target Group Protocol | HTTP |
| Target Group Port | 5000 |
| Application Inbound Access | Authorized ALB Traffic |
| Health Check Endpoint | Reachable Application Endpoint |
| Application Response | Successful HTTP Response |

By investigating these dependencies progressively, I was able to restore the communication path between the Load Balancer and the private application instance.

---

## 7️⃣ Step 7 - Successful Flask Execution and HTTP Health Check Responses

### Validating Application-Level Communication

After investigating the failed health checks and establishing the required application communication configuration, I verified the Flask application execution from the private EC2 environment.

### Flask Application Responding Successfully to HTTP Requests

![SecureTrack Flask Application Running and Returning Successful HTTP Responses](./screenshots/phase5-load-balancing/flask-running-health-checks.png)

The application terminal output confirms that Flask was successfully running on TCP port 5000.

More importantly, it records multiple incoming HTTP requests that received successful responses.

The application returned:

`HTTP 200 OK`

This represented a significant improvement over the previous unhealthy target condition.

---

### Application Runtime Observations

| Parameter | Observed Result |
| --- | --- |
| Application Framework | Flask |
| Application Process | Running |
| Network Binding | 0.0.0.0 |
| Application Port | 5000 |
| Loopback Endpoint | 127.0.0.1:5000 |
| Private Application Endpoint | 10.0.11.91:5000 |
| Observed Request Method | GET |
| Observed Request Path | / |
| HTTP Response Status | 200 OK |

The application logs also show incoming requests from two private IP addresses belonging to the public subnet address ranges.

| Observed Request Source | Corresponding Subnet |
| --- | --- |
| 10.0.1.118 | Public Subnet A — 10.0.1.0/24 |
| 10.0.2.172 | Public Subnet B — 10.0.2.0/24 |

These requests are consistent with communication from the Multi-AZ Load Balancer infrastructure.

The successful HTTP responses demonstrate that requests were reaching the application through the private network and that Flask was responding successfully.

---

### Why HTTP 200 Responses Matter

Receiving successful HTTP responses provides stronger evidence of application availability than relying exclusively on the EC2 instance state.

The observed results establish that:

- The Flask application process was running.
- The application was listening on the intended port.
- Incoming HTTP requests reached the application.
- The application successfully processed the observed requests.
- The application returned successful HTTP responses.

The next step was to verify that the Target Group recognized the application as healthy.

---

## 8️⃣ Step 8 - Target Group Health Recovery

### From Unhealthy to Healthy

After restoring application communication and obtaining successful HTTP responses, I returned to the AWS Management Console to inspect the Target Group health status.

The registered application instance was now classified as `Healthy`.

### Successful Target Group Health Validation

![SecureTrack Target Group Successfully Recovered to Healthy Status](./screenshots/phase5-load-balancing/target-healthy.png)

The screenshot confirms the successful recovery of the application target.

### Target Health Results

| Health Indicator | Before Troubleshooting | After Troubleshooting |
| --- | --- | --- |
| Total Registered Targets | 1 | 1 |
| Healthy Targets | 0 | 1 |
| Unhealthy Targets | 1 | 0 |
| Healthy Target Percentage | 0% | 100% |
| Unhealthy Target Percentage | 100% | 0% |
| Target Group Status | Unhealthy Target | Healthy Target |

The registered application target successfully transitioned from the unhealthy state to the healthy state.

This was one of the most important validation milestones of Phase 5.

---

### Application Health Recovery Progression

```text
        EC2 Instance Provisioned
                  |
                  v
          Target Group Created
                  |
                  v
       Application Load Balancer Created
                  |
                  v
        Application Target Registered
                  |
                  v
           Health Checks Failed
                  |
                  v
          Target Status: UNHEALTHY
                  |
                  v
       Application and Network Diagnosis
                  |
                  v
       Successful Flask HTTP Responses
                  |
                  v
            Target Status: HEALTHY
                  |
                  v
       Application Delivery Validated
```

This progression demonstrates the importance of validating the complete application delivery path rather than assuming that successfully created infrastructure resources will automatically work together.

---

### Operational Significance

Application health checks provide a mechanism for identifying backend application instances that are capable of responding to requests.

Under normal operating conditions, the Load Balancer routes requests to healthy registered targets.

When multiple healthy targets are available, this mechanism supports resilient traffic distribution.

AWS also implements fail-open behavior when all registered targets are unhealthy, which means application health checks must not be treated as an absolute guarantee that unhealthy targets will never receive traffic.

At this stage of SecureTrack, one application target had been validated successfully.

Additional application instances and Multi-AZ compute redundancy were introduced during Phase 6.

---

## 9️⃣ Step 9 - Successful Public Access to the SecureTrack Application

### The Final Application Delivery Milestone

With the Target Group reporting a healthy application instance, the final validation step was to access the SecureTrack application through the public Application Load Balancer endpoint.

AWS automatically provides a DNS hostname for an internet-facing Application Load Balancer.

This hostname serves as the public application entry point without requiring users to know the private IP addresses of the backend application instances.

The historical ALB endpoint used during the deployment was:

```text
http://securetrack-alb-437834905.us-east-1.elb.amazonaws.com
```

Using this endpoint, I successfully accessed the SecureTrack application from a web browser.

### SecureTrack Application Successfully Running Behind the ALB

![SecureTrack Cybersecurity Incident Dashboard Successfully Accessible Through AWS Application Load Balancer](./screenshots/phase5-load-balancing/app-running-alb.png)

The screenshot demonstrates that the SecureTrack application was successfully accessible through the public DNS endpoint of the Application Load Balancer.

This validated the complete HTTP application delivery path.

```text
Web Browser
     |
     | HTTP Request
     v
AWS Application Load Balancer
     |
     | Listener : 80
     v
Application Target Group
     |
     | HTTP : 5000
     v
Private EC2 Application Server
     |
     v
SecureTrack Flask Application
     |
     | Successful HTTP Response
     v
SecureTrack Incident Dashboard
```

The infrastructure was no longer limited to independently configured AWS resources.

It was now delivering a functional web application through a centralized AWS entry point.

---

## 🛡️ SecureTrack Application Functional Overview

SecureTrack was developed as a cybersecurity incident tracking application inspired by Security Operations Center (SOC) workflows.

The application provides an interface for organizing, displaying, and managing cybersecurity incident information.

The successfully deployed dashboard includes:

- Incident overview statistics.
- Total incident tracking.
- Open incident tracking.
- Investigation status tracking.
- Critical incident identification.
- Severity-based filtering.
- Status-based filtering.
- Incident creation controls.
- Incident viewing controls.
- Incident editing controls.
- Incident deletion controls.
- Incident source categorization.

The application dashboard provides a visual representation of cybersecurity incident information through a centralized interface.

---

### Application Dashboard Validation Data

The captured dashboard contains four demonstration incident records.

| Metric | Observed Value |
| --- | --- |
| Total Incidents | 4 |
| Open Incidents | 1 |
| Investigating Incidents | 1 |
| Critical Incidents | 1 |

The application also demonstrates different incident severity levels and investigation statuses.

### Incident Records Displayed

| Incident | Severity | Status | Source |
| --- | --- | --- | --- |
| Test 1 | Critical | Investigating | Security Hub |
| Test 2 | High | Open | CloudWatch |
| Test 3 | Medium | Resolved | GuardDuty |
| Test 4 | Low | Closed | WAF |

These records represent demonstration data used to illustrate the application interface and incident tracking capabilities.

The source labels represent cybersecurity service categories within the application.

They do not independently establish that automated ingestion APIs were implemented for Security Hub, CloudWatch, GuardDuty, or AWS WAF.

---

### Incident Management Capabilities

| Application Feature | Purpose |
| --- | --- |
| Incident Dashboard | Centralized Incident Overview |
| Severity Classification | Prioritize Incidents According to Impact |
| Status Management | Track Incident Investigation Progress |
| Source Categorization | Identify the Associated Security Service |
| Incident Creation | Register New Security Incidents |
| Incident Viewing | Inspect Incident Information |
| Incident Editing | Update Existing Incident Information |
| Incident Deletion | Remove Incident Records |
| Filtering | Organize and Locate Relevant Incidents |

The screenshot confirms the successful rendering of the dashboard and its incident records through the Application Load Balancer.

---

### Database Backend Validation

The captured application dashboard displays the database indicator:

`Local / SQLite`

This indicates that the dashboard screenshot was presented with the application's local database mode indicator.

During Phase 4, I separately established successful authenticated and encrypted connectivity to Amazon RDS PostgreSQL, created the `securetrack` database, and configured the application database connection through an environment variable.

[View the PostgreSQL Connectivity and Database Configuration](./screenshots/phase4-compute/app-connected-rds.png)

These are two distinct validation milestones:

- Successful public application delivery through the Application Load Balancer.
- Successful remote PostgreSQL connectivity and application database configuration.

The dashboard screenshot alone does not establish that the displayed incident records were retrieved from Amazon RDS.

Separating these validation results helps maintain accurate documentation of the different deployment stages.

For a fully scalable shared-data architecture, all application instances must consistently use the same persistent database backend rather than independently maintained local SQLite databases.

This is particularly important when introducing horizontal application scaling.

---

## 🔐 Application Delivery Security

### Protecting Backend Infrastructure

One of the major architectural advantages of this implementation is that the application can be accessed externally without directly exposing the application server.

Internet users communicate with the Application Load Balancer rather than individual EC2 instances.

The application server remains within its private subnet and does not require a public IPv4 address.

| Infrastructure Layer | Network Exposure |
| --- | --- |
| Application Load Balancer | Internet-facing |
| EC2 Application Instances | Private |
| PostgreSQL Database | Designed for Private Application Connectivity |
| Administrative Access | AWS Systems Manager |
| Public SSH Exposure | Not Required |
| Direct Public Flask Port | Not Required |

This architecture establishes separation between public application delivery, private application processing, database connectivity, and administrative access.

---

### HTTP vs. HTTPS Configuration

The initial SecureTrack deployment used HTTP on port 80 to validate application connectivity and Load Balancer functionality.

Although the ALB Security Group included TCP port 443, the captured listener configuration contains only an HTTP listener.

The browser screenshot also indicates that the application connection was not protected by HTTPS.

This is an important distinction between a functional demonstration deployment and a hardened production environment.

### Future HTTPS Architecture

```text
Internet Users
      |
      | HTTPS : 443
      v
Application Load Balancer
      |
      | AWS Certificate Manager Certificate
      |
      v
Application Target Group
      |
      | HTTP : 5000
      v
Private EC2 Application Instances
```

A future production-oriented implementation would introduce:

- A custom application domain name.
- Amazon Route 53 DNS configuration.
- AWS Certificate Manager certificate provisioning.
- An HTTPS listener on TCP port 443.
- HTTP-to-HTTPS redirection.
- Appropriate TLS security policies.
- Optional encryption between the ALB and backend application targets.

These enhancements would protect public application traffic in transit and establish a more production-oriented application delivery configuration.

---

## 📈 Load Balancing and High Availability Strategy

### Moving Beyond a Single Application Target

Although Phase 5 successfully established a functional application delivery path, the initial Target Group contained only one application instance.

This meant that application availability still depended on that individual EC2 instance.

The Application Load Balancer itself was distributed across two Availability Zones, but application-level compute redundancy required additional backend resources.

To address this limitation, the subsequent Auto Scaling phase introduced additional application instances.

---

### Single Instance Application Delivery

```text
              Application Load Balancer
                         |
                         v
                    Target Group
                         |
                         v
                  Single EC2 Instance
                         |
                         v
                    Application
```

In this initial configuration, the Load Balancer provides centralized application access and health monitoring.

However, if the only application instance becomes unavailable, no alternative healthy application instance is available to serve the workload.

---

### Multi-AZ Application Delivery

```text
              Application Load Balancer
                         |
                         v
                    Target Group
                         |
              +----------+----------+
              |                     |
              v                     v
         EC2 Instance          EC2 Instance
          us-east-1a            us-east-1b
              |                     |
              +----------+----------+
                         |
                         v
                  Shared Database
```

By introducing multiple application instances across separate Availability Zones, the architecture reduces its dependency on a single application server.

The Load Balancer manages application traffic distribution, while EC2 Auto Scaling manages application instance capacity.

This combination establishes the foundation for a resilient and horizontally scalable application architecture.

Complete end-to-end resilience also depends on database availability, shared application state, and the availability of supporting network services.

The implementation and validation of the additional application instances are documented in Phase 6.

---

## 📊 Phase 5 - Infrastructure Validation Summary

| Validation Check | Result |
| --- | --- |
| Target Group Creation | Successful |
| Initial EC2 Target Registration | Successful |
| Application Load Balancer Creation | Successful |
| Internet-facing Load Balancer | Confirmed |
| Multi-AZ ALB Deployment | Confirmed |
| Availability Zones Enabled | 2 |
| HTTP Listener Configuration | Successful |
| Listener Port | 80 |
| Target Group Port | 5000 |
| Target Group Association | Successful |
| Initial Health Check Failure | Identified |
| Application Troubleshooting | Performed |
| Flask Application Execution | Successful |
| Successful HTTP Responses | Observed |
| Final Healthy Targets | 1 |
| Final Unhealthy Targets | 0 |
| Public Application Access | Successful |
| SecureTrack Dashboard Rendering | Successful |
| Demonstration Incident Records | 4 |
| HTTPS Integration | Future Enhancement |
| Auto Scaling Integration | Implemented in Phase 6 |

---

## 💰 Load Balancer Cost Awareness

Introducing an Application Load Balancer also adds an independent infrastructure cost component.

Unlike the application server, the Load Balancer remains a separate managed AWS resource with its own billing model.

Application Load Balancer costs can depend on:

- Load Balancer running time.
- Load Balancer Capacity Unit consumption.
- New connections.
- Active connections.
- Processed data.
- Rule evaluations.
- Applicable data transfer charges.
- Public IPv4 address usage.

Even when an application receives limited traffic, a provisioned Application Load Balancer can continue generating infrastructure charges.

This reinforced the importance of managing the complete resource lifecycle.

For a temporary development or portfolio environment, unnecessary Load Balancer resources should be removed when the environment is no longer required.

For a production workload, the additional cost must be evaluated against the availability, scalability, and operational benefits provided by centralized application delivery.

Actual cost observations will be discussed during Phase 7.

---

## 🧠 Key Load Balancing and Troubleshooting Lessons

### 1. Infrastructure Availability Is Different from Application Availability

An EC2 instance can be running while its application remains unavailable.

Similarly, an Application Load Balancer can be active while its registered targets fail their health checks.

Successful cloud deployment therefore requires validation at both infrastructure and application levels.

---

### 2. Application Ports Must Remain Consistent

The SecureTrack deployment highlighted the difference between the public Load Balancer listener port and the backend application listening port.

The initial application Security Group configuration used port 80, while the Flask application and Target Group used port 5000.

Application deployment requires alignment between:

- Application listening ports.
- Target Group ports.
- Security Group rules.
- Health check settings.
- Load Balancer traffic forwarding.

---

### 3. Application Binding Affects Network Accessibility

An application listening exclusively on a loopback interface cannot directly receive requests through the EC2 instance's private network interface.

Configuring the application to listen on the appropriate interface is an essential part of Load Balancer integration.

---

### 4. Health Checks Are an Operational Availability Mechanism

Health checks allow the Load Balancer to evaluate the availability of registered application targets.

They provide a useful operational signal for identifying application-level failures.

However, successful health checks do not necessarily validate every application feature, database operation, or business workflow.

More comprehensive production environments require additional monitoring and application-level validation.

---

### 5. Troubleshooting Should Follow the Complete Communication Path

Infrastructure problems should not be investigated by randomly modifying resources.

A structured troubleshooting approach should follow the request path from the public entry point through networking, security, application execution, and supporting services.

This allows problems to be isolated more effectively and reduces unnecessary infrastructure changes.

---

### 6. Public Application Access Does Not Require Public Application Servers

The SecureTrack deployment demonstrates that an internet-facing Application Load Balancer can provide external access to application resources hosted within private subnets.

This separation improves infrastructure organization and reduces the need for direct public access to backend resources.

---

### 7. Multi-AZ Load Balancing Requires Multi-AZ Compute for Application Redundancy

Deploying a Load Balancer across multiple Availability Zones provides presentation-layer resilience.

However, application-level redundancy also requires healthy application instances distributed across the enabled Availability Zones.

This requirement motivated the Auto Scaling implementation introduced in Phase 6.

---

### 8. Shared Application State Matters When Scaling

Multiple application instances should not independently maintain persistent application data in separate local databases.

A scalable application architecture requires a consistent shared-data strategy.

The Amazon RDS PostgreSQL layer provides the intended centralized persistent storage foundation for SecureTrack.

---

### 9. Functional Deployment Is Different from Production Hardening

The successful HTTP deployment demonstrates application functionality and infrastructure integration.

However, a production-oriented environment requires additional security and operational controls.

These include HTTPS, production-grade WSGI application serving, disabled debug mode, managed application processes, access controls, secret management, and comprehensive monitoring.

---

## ✅ Phase 5 - Load Balancing Outcomes

At the end of this phase, I had successfully established a functional application delivery architecture for SecureTrack.

The implementation achieved the following milestones:

- ✅ Successful creation of the application Target Group.
- ✅ Successful registration of the initial EC2 application target.
- ✅ Successful deployment of an internet-facing Application Load Balancer.
- ✅ Load Balancer deployment across two Availability Zones.
- ✅ Successful HTTP listener configuration.
- ✅ Successful forwarding configuration to the application Target Group.
- ✅ Identification of initial application health check failures.
- ✅ Application and network connectivity troubleshooting.
- ✅ Successful Flask application execution on TCP port 5000.
- ✅ Successful HTTP 200 responses from the application.
- ✅ Recovery of the initial unhealthy application target.
- ✅ Achievement of one healthy target and zero unhealthy targets.
- ✅ Successful external application access through the ALB DNS endpoint.
- ✅ Successful rendering of the SecureTrack incident dashboard.
- ✅ Preservation of private application server network placement.
- ✅ Establishment of the foundation for EC2 Auto Scaling integration.

This phase demonstrated the practical integration of application deployment, networking, security, traffic routing, and infrastructure troubleshooting.

SecureTrack was now accessible through a centralized public AWS endpoint while its application server remained within the private infrastructure environment.

The architecture was ready to progress from single-instance application delivery to a distributed Multi-AZ compute environment.

---

## ⭐ Skills Demonstrated in Phase 5

- AWS Elastic Load Balancing.
- Application Load Balancer Deployment.
- Layer 7 Application Traffic Routing.
- ALB Listener Configuration.
- Target Group Configuration.
- EC2 Target Registration.
- Multi-AZ Network Architecture.
- Application Health Check Configuration.
- Application Availability Validation.
- AWS Security Group Integration.
- Application Port Configuration.
- Private Network Connectivity.
- HTTP Protocol Troubleshooting.
- Flask Application Troubleshooting.
- Application Process Validation.
- AWS Systems Manager Administration.
- Cloud Infrastructure Incident Diagnosis.
- End-to-End HTTP Application Delivery.
- Application Availability Engineering.
- High Availability Architecture Design.
- Horizontal Scalability Planning.
- Infrastructure Security Design.
- Load Balancer Cost Awareness.
- Cloud Infrastructure Technical Documentation.

---

## 🔄 Transition to Phase 6 - Auto Scaling

With the Application Load Balancer successfully deployed, the application health check issue resolved, and the SecureTrack dashboard accessible through the public ALB endpoint, the next challenge was to improve application availability and compute scalability.

Although the application delivery architecture was now functional, the initial implementation still depended on a single EC2 application instance.

This introduced a single point of failure at the application processing layer.

To address this limitation, I moved toward a standardized and scalable compute architecture using Amazon EC2 Auto Scaling.

The next phase focuses on:

- Creating a custom Amazon Machine Image.
- Standardizing the application server configuration.
- Creating an EC2 Launch Template.
- Deploying an EC2 Auto Scaling Group.
- Configuring minimum, desired, and maximum capacity.
- Distributing application instances across two Availability Zones.
- Integrating the Auto Scaling Group with the Application Load Balancer Target Group.
- Validating the successful launch of additional application instances.
- Validating multiple healthy application targets.
- Establishing the foundation for automated instance replacement and dynamic capacity management.

This marks the transition from a functional single-instance application delivery architecture to a distributed and horizontally scalable AWS infrastructure.

---


# Phase 6 - Auto Scaling: From a Single Application Server to a Highly Available Multi-AZ Compute Architecture

## 🚀 Phase 6 Overview

After successfully deploying the SecureTrack application, integrating the Application Load Balancer, resolving the initial health check failures, and validating public application access, the next challenge was to improve the resilience and scalability of the compute infrastructure.

At the end of Phase 5, SecureTrack was operational and accessible through the Application Load Balancer.

However, despite the successful application deployment, the architecture still depended on a single EC2 application instance.

This introduced several architectural limitations:

- A single point of failure at the application layer.
- Limited application processing capacity.
- Dependency on manual server configuration.
- Increased operational effort when deploying additional instances.
- Limited ability to respond to changing workload requirements.
- Potential application downtime if the initial instance became unavailable.

Although the Application Load Balancer was already distributed across two Availability Zones, the compute layer needed additional redundancy to benefit from the Multi-AZ architecture.

To address these limitations, I implemented Amazon EC2 Auto Scaling using a custom Amazon Machine Image and a standardized EC2 Launch Template.

The objective was to move beyond traditional manual server provisioning and establish a more resilient, repeatable, and horizontally scalable compute environment.

This phase represents one of the most important architectural transformations of the SecureTrack project.

---

## 🎯 Phase 6 Objectives

The main objectives of this phase were:

- Eliminate dependency on a single application server.
- Create a reusable application server image.
- Standardize EC2 instance provisioning.
- Create a dedicated EC2 Launch Template.
- Deploy an EC2 Auto Scaling Group.
- Configure minimum, desired, and maximum compute capacity.
- Distribute application instances across two Availability Zones.
- Integrate Auto Scaling with the Application Load Balancer.
- Automatically provision additional application instances.
- Validate EC2 instance health.
- Validate multiple healthy application targets.
- Establish the foundation for automated instance replacement.
- Prepare the infrastructure for demand-based horizontal scaling.
- Maintain consistency across application server environments.

---

## 🏗️ Auto Scaling Architecture Overview

The scalable SecureTrack compute architecture combines four complementary AWS infrastructure components.

| Component | AWS Service | Responsibility |
| --- | --- | --- |
| Custom Server Image | Amazon Machine Image | Provide a reusable application server configuration |
| Instance Configuration | EC2 Launch Template | Standardize instance provisioning parameters |
| Capacity Management | EC2 Auto Scaling Group | Maintain and manage application instance capacity |
| Application Traffic Distribution | Application Load Balancer | Distribute incoming requests among registered targets |
| Backend Registration | Target Group | Register and monitor application instances |
| Network Resilience | Multi-AZ Private Subnets | Distribute application infrastructure across Availability Zones |
| Persistent Data Layer | Amazon RDS PostgreSQL | Provide centralized relational database infrastructure |

These components work together to establish the foundation for a resilient application delivery architecture.

Rather than manually configuring every new EC2 instance, the infrastructure uses a reusable machine image and a centralized instance provisioning configuration.

---

### Scalable Compute Architecture

```text
                    Internet Users
                           |
                           | HTTP : 80
                           v
                 Application Load Balancer
                     securetrack-alb
                           |
                           v
                      Target Group
                     securetrack-tg
                           |
                           | HTTP : 5000
                           v
              +----------------------------+
              |     Auto Scaling Group     |
              |       securetrack-asg      |
              |                            |
              | Minimum Capacity : 2       |
              | Desired Capacity : 2       |
              | Maximum Capacity : 4       |
              +-------------+--------------+
                            |
                +-----------+-----------+
                |                       |
                v                       v
          EC2 Instance            EC2 Instance
           us-east-1a              us-east-1b
                |                       |
                +-----------+-----------+
                            |
                            | PostgreSQL : 5432
                            v
                    Amazon RDS PostgreSQL
```

The diagram represents the intended steady-state architecture managed by the Auto Scaling Group.

During implementation validation, the original application instance also remained present alongside the two additional application instances, resulting in three registered targets.

---

## 1️⃣ Step 1 - Creating a Custom Amazon Machine Image

### The Challenge of Manual Server Configuration

During Phase 4, I manually configured the initial EC2 application server.

This process included:

- Establishing secure administrative access.
- Preparing the Linux server environment.
- Configuring the Python runtime.
- Installing application dependencies.
- Deploying the SecureTrack application source code.
- Configuring the Flask application.
- Establishing PostgreSQL connectivity.
- Validating application execution.
- Troubleshooting application communication.

Although this approach successfully established a functional application server, repeating the same procedure manually for every additional EC2 instance would introduce unnecessary operational complexity.

As the infrastructure grows, manually configured servers can become inconsistent.

Different package versions, configuration files, application settings, or runtime environments can lead to unexpected application behavior.

To address this challenge, I created a custom Amazon Machine Image from the configured SecureTrack application environment.

The AMI was named:

`securetrack-app-ami`

---

### Custom AMI Creation

![SecureTrack Custom Application Amazon Machine Image Successfully Created](./screenshots/phase6-auto-scaling/ami-created.png)

The AWS Management Console confirms that the custom Amazon Machine Image was successfully created and reached the `Available` state.

The image was specifically prepared as a reusable foundation for the SecureTrack Flask application environment.

---

### Amazon Machine Image Configuration

| Parameter | Configuration |
| --- | --- |
| AMI Name | securetrack-app-ami |
| Description | SecureTrack Flask application AMI |
| Image Type | Machine |
| Platform | Linux/UNIX |
| Architecture | x86_64 |
| Virtualization Type | HVM |
| Root Device Type | EBS |
| Root Device Name | /dev/xvda |
| Root Volume Size | 8 GiB |
| Storage Volume Type | gp3 |
| Boot Mode | UEFI Preferred |
| AWS Region | us-east-1 |
| Creation Date | May 5, 2026 |
| AMI Status | Available |

The custom AMI provides the standardized image required to provision additional SecureTrack application instances.

---

### Why Create a Custom AMI?

An Amazon Machine Image provides the information and associated storage snapshots required to launch EC2 instances with a predefined server configuration.

Instead of starting every application server from a generic operating system image, a custom AMI allows the infrastructure to reuse an existing application environment.

This approach provides several advantages:

- Consistent operating system configuration.
- Consistent application dependencies.
- Reduced repetitive installation procedures.
- Improved deployment reproducibility.
- Reduced manual configuration errors.
- Simplified application server replacement.
- Faster provisioning of application environments.
- Improved compatibility with Auto Scaling.

The objective was to transform the manually configured application server into a reusable infrastructure component.

---

### Manual Provisioning vs. AMI-Based Provisioning

| Deployment Characteristic | Manual Server Configuration | Custom AMI-Based Configuration |
| --- | --- | --- |
| Operating System Preparation | Repeated Manually | Reusable Image |
| Dependency Installation | Repeated for Each Instance | Standardized Environment |
| Application Configuration | Manually Repeated | Reusable Configuration |
| Configuration Consistency | Dependent on Manual Operations | Improved Consistency |
| Instance Replacement | Requires Additional Configuration | Launch from Existing Image |
| Auto Scaling Integration | More Complex | Directly Supported Through Launch Templates |
| Operational Effort | Increases with Instance Count | Reduced Repetitive Configuration |
| Infrastructure Reproducibility | More Difficult | Improved |

This architectural decision establishes an important foundation for infrastructure standardization.

---

### AMI-Based Deployment Workflow

```text
Initial EC2 Application Server
              |
              v
Operating System Configuration
              |
              v
Python and Flask Dependencies
              |
              v
SecureTrack Application Deployment
              |
              v
Application Runtime Validation
              |
              v
Custom Amazon Machine Image
       securetrack-app-ami
              |
              v
Reusable Application Environment
```

Rather than repeating the complete application installation procedure, additional EC2 instances can now be provisioned using the standardized machine image.

---

### AMI Security and Lifecycle Considerations

Creating reusable machine images also introduces important security and maintenance responsibilities.

Sensitive information should not be permanently embedded within a reusable AMI.

This includes:

- Database passwords.
- Permanent AWS access keys.
- API tokens.
- Sensitive environment files.
- Private authentication material.
- Unnecessary application logs.
- Local development data that should not be replicated.

Application instances should retrieve their required sensitive configuration through an authorized runtime mechanism.

The AWS Secrets Manager infrastructure established during Phase 2 provides the foundation for centralized credential management.

A production-oriented image lifecycle should also include:

- Regular operating system updates.
- Application dependency updates.
- Vulnerability scanning.
- Image version management.
- Removal of obsolete machine images.
- Management of associated EBS snapshots.
- Automated application startup configuration.

These considerations are important because an AMI reproduces disk contents, but it does not preserve running application processes or manually exported shell environment variables.

Application startup and runtime configuration must therefore be handled consistently whenever a new instance is launched.

The creation of the SecureTrack AMI establishes the initial foundation for a more automated image management strategy.

---

## 2️⃣ Step 2 - Creating the EC2 Launch Template

### Standardizing Instance Provisioning

After creating the custom application AMI, the next step was to define how additional EC2 instances should be provisioned.

Although the AMI provides the reusable server image, it does not independently define all the infrastructure parameters required to launch an application instance.

Additional configuration is required to determine how the instance will operate within the AWS environment.

To centralize this configuration, I created an EC2 Launch Template named:

`securetrack-launch-template`

The Launch Template provides a standardized infrastructure configuration that can be reused by Amazon EC2 Auto Scaling.

---

### Launch Template Creation

![SecureTrack EC2 Launch Template Successfully Created](./screenshots/phase6-auto-scaling/launch-template-created.png)

The AWS Management Console confirms the successful creation of the Launch Template.

Both request initialization and Launch Template creation completed successfully.

---

### Launch Template Configuration

The Launch Template was subsequently used by the SecureTrack Auto Scaling Group.

| Parameter | Configuration |
| --- | --- |
| Launch Template Name | securetrack-launch-template |
| Amazon Machine Image | securetrack-app-ami |
| Instance Type | t3.micro |
| Application Security Group | securetrack-app-sg |
| Template Version Selection | Default |
| AWS Region | us-east-1 |
| Primary Purpose | Standardized Application Instance Provisioning |
| Creation Status | Successful |

The Auto Scaling Group configuration confirms that the Launch Template references the custom SecureTrack AMI, the `t3.micro` instance type, and the application Security Group.

Additional settings such as IAM instance profiles, instance metadata options, storage configuration, and application startup instructions can also be managed through Launch Templates.

The initial EC2 security configuration established during Phase 4 provides the intended baseline for these settings.

---

### Why Use a Launch Template?

An EC2 Launch Template centralizes the infrastructure configuration required to create additional EC2 instances.

Without a Launch Template, each instance would need to be configured independently.

This would increase operational effort and introduce additional opportunities for configuration inconsistencies.

Using a Launch Template provides several advantages:

- Standardized EC2 instance configuration.
- Reusable machine image selection.
- Consistent instance type selection.
- Centralized Security Group association.
- Support for IAM instance profile configuration.
- Support for instance metadata configuration.
- Support for application bootstrap instructions.
- Infrastructure configuration versioning.
- Integration with EC2 Auto Scaling.
- Compatibility with future Infrastructure as Code implementation.

This approach separates application image management from instance provisioning configuration.

---

### AMI vs. Launch Template

| Responsibility | Custom AMI | EC2 Launch Template |
| --- | --- | --- |
| Operating System Image | Yes | References AMI |
| Application Files | Can Be Included | References AMI |
| Installed Dependencies | Can Be Included | References AMI |
| EC2 Instance Type | No | Yes |
| Security Group Configuration | No | Yes |
| IAM Instance Profile | No | Supported |
| Instance Metadata Options | No | Supported |
| Startup User Data | No | Supported |
| Provisioning Configuration Versioning | Image Versions | Template Versions |
| Instance Capacity Management | No | Used by Auto Scaling Group |

The AMI defines the reusable server image, while the Launch Template defines how instances are provisioned.

Together, these components establish the foundation for standardized and repeatable compute infrastructure.

---

### Infrastructure Provisioning Workflow

```text
Custom Application AMI
   securetrack-app-ami
            |
            v
    EC2 Launch Template
 securetrack-launch-template
            |
            +-- Instance Type
            |
            +-- Application Security Group
            |
            +-- Machine Image
            |
            +-- Additional Instance Settings
            |
            v
     Standardized EC2 Instance
```

This architecture reduces the dependency on manually configuring individual application servers.

---

## 3️⃣ Step 3 - Creating the EC2 Auto Scaling Group

### Moving from Manual Provisioning to Automated Capacity Management

With the custom AMI and Launch Template successfully created, the next objective was to introduce automated compute capacity management.

The initial SecureTrack application depended on a single EC2 instance.

Although that instance was successfully serving application requests, its failure could affect application availability.

To address this limitation, I created an Amazon EC2 Auto Scaling Group named:

`securetrack-asg`

The Auto Scaling Group uses the Launch Template to provision application instances based on its configured capacity requirements.

---

### Auto Scaling Group Creation

![SecureTrack EC2 Auto Scaling Group Successfully Created](./screenshots/phase6-auto-scaling/asg-creation-success.png)

The AWS Management Console confirms the successful creation of the Auto Scaling Group.

Immediately after creation, the group displayed the status:

`Updating capacity`

At the time of this initial screenshot, the Auto Scaling Group had not yet completed the provisioning of its desired application capacity.

The configuration specified a desired capacity of two instances.

---

### Initial Auto Scaling Group Configuration

| Parameter | Configuration |
| --- | --- |
| Auto Scaling Group Name | securetrack-asg |
| Launch Template | securetrack-launch-template |
| Minimum Capacity | 2 Instances |
| Desired Capacity | 2 Instances |
| Maximum Capacity | 4 Instances |
| Initial Instance Count | 0 |
| Initial Status | Updating Capacity |
| Creation Status | Successful |

The Auto Scaling Group subsequently began provisioning the application instances required to satisfy its desired capacity.

---

### Understanding the Initial Capacity Update

Creating an Auto Scaling Group does not necessarily mean that its configured application instances are immediately available.

The service must first:

1. Evaluate the desired capacity.
2. Select appropriate infrastructure placement.
3. Launch EC2 instances using the configured Launch Template.
4. Wait for instance initialization.
5. Register instances with the associated Target Group when configured.
6. Allow the instances to complete the required health checks.

The initial `Updating capacity` status therefore represents an expected provisioning stage.

It does not indicate that the Auto Scaling Group creation failed.

---

## 4️⃣ Step 4 - Configuring Auto Scaling Capacity

### Defining the Compute Capacity Boundaries

One of the most important aspects of EC2 Auto Scaling is defining the capacity limits within which the infrastructure can operate.

Rather than allowing application instances to be provisioned without defined boundaries, I configured explicit minimum, desired, and maximum capacity values.

The capacity configuration was selected to establish application redundancy while maintaining control over compute expenditure.

---

### Auto Scaling Group Capacity Configuration

![SecureTrack Auto Scaling Group Minimum Desired and Maximum Capacity Configuration](./screenshots/phase6-auto-scaling/auto-scaling-group-created.png)

The Auto Scaling Group successfully reached its desired capacity.

The AWS Management Console displayed:

`At desired capacity`

This confirms that the group had provisioned the capacity required by its configuration.

---

### Verified Capacity Configuration

| Parameter | Configuration |
| --- | --- |
| Auto Scaling Group | securetrack-asg |
| Minimum Capacity | 2 |
| Desired Capacity | 2 |
| Maximum Capacity | 4 |
| Desired Capacity Type | Units — Number of Instances |
| Launch Template | securetrack-launch-template |
| Instance Type | t3.micro |
| AMI | securetrack-app-ami |
| Template Version | Default |
| Creation Date | May 5, 2026 |
| Group Status | At Desired Capacity |

---

### Understanding Minimum, Desired, and Maximum Capacity

#### Minimum Capacity - 2 Instances

The minimum capacity defines the lower configured capacity boundary of the Auto Scaling Group.

For SecureTrack, I selected a minimum capacity of two instances to establish a redundant application compute environment.

This provides the foundation for maintaining application capacity across multiple Availability Zones.

The configured minimum represents the capacity target maintained by the service, rather than a guarantee that two healthy instances will be available at every moment during failures or replacement operations.

#### Desired Capacity — 2 Instances

The desired capacity defines the number of application instances that the Auto Scaling Group attempts to maintain.

For the initial SecureTrack implementation, the desired capacity was configured as two instances.

This allows the infrastructure to establish its normal application compute capacity without requiring the manual launch of every instance.

#### Maximum Capacity — 4 Instances

The maximum capacity defines the upper configured capacity boundary of the Auto Scaling Group.

For SecureTrack, I configured a maximum capacity of four instances.

This provides additional room for horizontal scaling while limiting the maximum configured compute capacity of the group.

---

### Capacity Management Strategy

```text
Minimum Capacity       Desired Capacity       Maximum Capacity
       2                      2                      4
       |                      |                      |
       v                      v                      v

     [EC2]                  [EC2]                  [EC2]
     [EC2]                  [EC2]                  [EC2]
                                                   [EC2]
                                                   [EC2]

  Baseline Capacity     Normal Capacity       Scaling Boundary
```

The configured maximum permits the group to expand from two to four instances when an appropriate scaling action changes the desired capacity.

This represents a potential 100% increase in the number of instances managed by the Auto Scaling Group.

However, it does not represent a measured 100% increase in application throughput.

Actual application performance depends on workload behavior, database capacity, resource utilization, and application architecture.

---

### Why Use a Capacity Range of 2–4 Instances?

The selected capacity range provides a balance between:

- Application redundancy.
- Infrastructure availability.
- Horizontal scaling flexibility.
- Compute resource consumption.
- Operational cost control.
- Infrastructure demonstration requirements.

Maintaining two instances provides the foundation for application-layer redundancy.

Allowing up to four instances establishes additional compute capacity for future workload growth.

For a production environment, these capacity values should be determined through workload analysis, performance testing, application response time requirements, and cost considerations.

---

## 5️⃣ Step 5 - Multi-AZ Application Instance Provisioning

### Distributing the Compute Layer Across Availability Zones

One of the fundamental objectives of the SecureTrack architecture was to reduce dependency on a single Availability Zone.

During Phase 1, I created two dedicated private application subnets across separate Availability Zones.

| Application Subnet | Availability Zone | CIDR Block |
| --- | --- | --- |
| securetrack-private-app-subnet-a | us-east-1a | 10.0.11.0/24 |
| securetrack-private-app-subnet-b | us-east-1b | 10.0.12.0/24 |

These subnets provide the network foundation required for distributing application instances across the two Availability Zones.

The Auto Scaling implementation introduces additional application instances into this distributed compute environment.

---

### Successfully Provisioned EC2 Application Instances

![SecureTrack EC2 Instances Successfully Running Across Two Availability Zones](./screenshots/phase6-auto-scaling/asg-instances.png)

The EC2 Management Console confirms the presence of three running `t3.micro` instances associated with the SecureTrack deployment context.

The screenshot also shows that all three running instances passed their EC2 status checks.

---

### Observed EC2 Instance Distribution

| Instance | Instance Type | Availability Zone | Instance State | EC2 Status Checks |
| --- | --- | --- | --- | --- |
| Initial SecureTrack EC2 | t3.micro | us-east-1a | Running | 3/3 Passed |
| Additional Application Instance 1 | t3.micro | us-east-1a | Running | 3/3 Passed |
| Additional Application Instance 2 | t3.micro | us-east-1b | Running | 3/3 Passed |

The highlighted additional instances demonstrate successful compute provisioning across two Availability Zones.

This represents an important improvement over the initial single-instance compute architecture.

---

### Availability Zone Distribution

```text
               AWS Region: us-east-1

  +----------------------+----------------------+
  | Availability Zone A  | Availability Zone B  |
  |     us-east-1a       |     us-east-1b       |
  |                      |                      |
  |  Initial EC2         |                      |
  |  Status: Running     |                      |
  |                      |                      |
  |  Additional EC2 1    |  Additional EC2 2    |
  |  Status: Running     |  Status: Running     |
  |                      |                      |
  |  Status Checks: 3/3  |  Status Checks: 3/3  |
  +----------------------+----------------------+
```

The deployment establishes application compute resources across separate Availability Zones.

This reduces the dependency on infrastructure located exclusively within one Availability Zone.

---

### Understanding the Three Running Instances

An important observation during this phase was that the Auto Scaling Group had a desired capacity of two instances, while the application infrastructure contained three running EC2 instances.

The original `securetrack-ec2` application server was still present during the validation stage.

The two additional highlighted instances are consistent with the new capacity provisioned by the Auto Scaling Group.

The observed architecture can therefore be understood as:

| Compute Resource | Observed or Configured Quantity |
| --- | --- |
| Original Application Instance | 1 |
| Auto Scaling Group Desired Capacity | 2 |
| Total Running SecureTrack Application Instances | 3 |
| Total Registered Application Targets | 3 |

The original standalone instance and the two newly provisioned instances explain the observed total of three application targets.

The exact membership of each instance can be confirmed through the Auto Scaling Group's Instance Management view.

This distinction is important because the desired capacity of an Auto Scaling Group applies to the instances managed by that group.

It does not necessarily represent the total number of instances registered with an associated Target Group.

---

### Why Multi-AZ Compute Matters

Distributing application instances across multiple Availability Zones provides several architectural advantages:

- Reduced dependency on a single infrastructure location.
- Improved application-layer fault tolerance.
- Additional application processing capacity.
- Improved compatibility with distributed application delivery.
- Greater flexibility during instance replacement.
- Improved infrastructure maintenance options.
- Reduced risk associated with individual instance failures.

However, complete application availability also depends on other architectural components, including the database layer, application runtime configuration, network services, and shared application state.

Multi-AZ compute deployment is therefore an essential component of high availability, rather than an independent guarantee of uninterrupted service.

---

## 6️⃣ Step 6 — Integrating Auto Scaling with the Application Load Balancer

### Connecting Compute Capacity Management and Application Delivery

During Phase 5, I successfully integrated the original SecureTrack application instance with the Application Load Balancer.

The Target Group named `securetrack-tg` was configured to forward HTTP traffic to application instances on TCP port 5000.

The next architectural objective was to extend this application delivery model to the additional compute resources provisioned through Auto Scaling.

The integration combines two complementary responsibilities:

- Amazon EC2 Auto Scaling manages application instance capacity.
- The Application Load Balancer manages application traffic distribution.

Neither component alone provides the complete scalable application delivery architecture.

Together, they establish a more resilient infrastructure model.

---

### Auto Scaling and Load Balancer Integration

```text
               EC2 Auto Scaling Group
                  securetrack-asg
                         |
                         v
                Provision EC2 Instances
                         |
                         v
                Register with Target Group
                   securetrack-tg
                         |
                         v
                Perform Health Checks
                         |
                         v
                  Healthy Application
                         |
                         v
                Receive ALB Requests
```

When the Target Group is associated with the Auto Scaling Group, newly launched application instances can be registered automatically.

Once a target satisfies the configured health check requirements, it becomes eligible to receive application traffic under normal operating conditions.

Similarly, instances removed from the Auto Scaling Group can be deregistered from the associated Target Group.

This reduces the operational effort required to manage application capacity manually.

---

### Separation of Infrastructure Responsibilities

| Infrastructure Component | Primary Responsibility |
| --- | --- |
| Custom AMI | Standardized Application Server Image |
| Launch Template | Instance Provisioning Configuration |
| Auto Scaling Group | Instance Capacity Management |
| Target Group | Application Target Registration and Health Evaluation |
| Application Load Balancer | Application Traffic Distribution |
| Amazon RDS | Centralized Database Infrastructure |
| Amazon CloudWatch | Infrastructure and Application Delivery Metrics |

This separation allows each infrastructure service to focus on its specific operational responsibility.

It also improves the maintainability and scalability of the overall architecture.

---

## 7️⃣ Step 7 - Validating Multiple Healthy Application Targets

### The Final Auto Scaling Validation Milestone

After the additional EC2 instances had been successfully provisioned, the next step was to validate application availability through the existing Application Load Balancer.

Successfully launching additional EC2 instances is not sufficient to establish a functional scalable application environment.

Each instance must also be capable of responding to application requests.

During Phase 5, I had already encountered and resolved an unhealthy Target Group condition.

This experience reinforced the importance of validating application availability rather than relying exclusively on EC2 infrastructure status indicators.

I therefore examined the SecureTrack Target Group after the additional application instances were introduced.

---

### Successful Multi-Instance Target Group Validation

![SecureTrack Auto Scaling Deployment with Three Healthy Application Targets](./screenshots/phase6-auto-scaling/asg-targets-healthy.png)

The AWS Management Console confirmed that all three registered application targets were healthy.

This was one of the most significant operational validation milestones of the SecureTrack project.

---

### Verified Target Group Configuration

| Parameter | Configuration |
| --- | --- |
| Target Group | securetrack-tg |
| Associated Load Balancer | securetrack-alb |
| Target Type | Instance |
| Protocol | HTTP |
| Application Port | 5000 |
| Protocol Version | HTTP/1.1 |
| IP Address Type | IPv4 |
| Total Registered Targets | 3 |
| Healthy Targets | 3 |
| Unhealthy Targets | 0 |
| Unused Targets | 0 |
| Initial Targets | 0 |
| Draining Targets | 0 |
| Anomalous Targets Reported | 0 |
| Healthy Target Percentage at Capture | 100% |

The successful result confirms that all three registered application targets satisfied the Target Group health check requirements at the time of validation.

This demonstrates that the Load Balancer could communicate successfully with multiple application instances.

---

### Application Availability Evolution

The following table illustrates the progression of application delivery throughout the implementation.

| Implementation Stage | Registered Targets | Healthy Targets | Unhealthy Targets |
| --- | --- | --- | --- |
| Initial Load Balancer Integration | 1 | 0 | 1 |
| After Health Check Troubleshooting | 1 | 1 | 0 |
| After Auto Scaling Integration | 3 | 3 | 0 |

This progression demonstrates the transformation of SecureTrack from an initially unhealthy application delivery configuration into a functional multi-instance application environment.

---

### Target Health Progression

```text
Initial ALB Deployment

Healthy Targets:     0
Unhealthy Targets:   1

[ UNHEALTHY ]

          |
          v

After Troubleshooting

Healthy Targets:     1
Unhealthy Targets:   0

[ HEALTHY ]

          |
          v

After Auto Scaling Integration

Healthy Targets:     3
Unhealthy Targets:   0

[ HEALTHY ] [ HEALTHY ] [ HEALTHY ]
```

The final validation showed a healthy target ratio of 100%.

This represents the health status observed during the deployment validation and should not be interpreted as a long-term uptime measurement or an application availability SLA.

---

### EC2 Status Checks vs. ALB Health Checks

An important technical distinction in this phase is the difference between EC2 infrastructure health checks and Application Load Balancer health checks.

| Validation Mechanism | EC2 Status Checks | ALB Health Checks |
| --- | --- | --- |
| Primary Focus | Instance Infrastructure Health | Application Endpoint Availability |
| Resource Evaluated | EC2 Instance | Registered Application Target |
| Validation Type | System, Instance and Attached EBS Checks | Application-Level Response |
| Detects Application HTTP Failure | Not Necessarily | Yes, for the Checked Endpoint |
| SecureTrack Result | 3/3 Checks Passed per Running Instance | 3/3 Targets Healthy |

Both validation mechanisms are important.

The EC2 status checks confirm that the underlying instances satisfy their infrastructure health requirements.

The ALB health checks confirm that the registered application targets satisfy the configured application-level health requirements.

Using both mechanisms provides a more comprehensive view of application infrastructure health.

---

## 🔄 Auto Scaling Operational Behavior

### Maintaining Desired Application Capacity

One of the primary advantages of EC2 Auto Scaling is its ability to maintain the configured desired capacity.

In the SecureTrack architecture, the Auto Scaling Group attempts to maintain two managed application instances under the initial desired capacity configuration.

If an instance managed by the Auto Scaling Group becomes unhealthy according to the group's configured health checks, the service can replace it with a new instance based on the Launch Template.

This reduces the dependency on manually provisioning replacement application servers.

---

### Expected Instance Replacement Workflow

```text
Application Instance Becomes Unhealthy
                  |
                  v
    Auto Scaling Health Evaluation
                  |
                  v
       Unhealthy Instance Identified
                  |
                  v
       Replacement Instance Launched
                  |
                  v
       Launch Template Configuration
                  |
                  v
          Custom Application AMI
                  |
                  v
        Application Initialization
                  |
                  v
        Target Group Registration
                  |
                  v
       Application Health Validation
                  |
                  v
       Desired Capacity Restoration
```

The custom AMI and Launch Template provide the reusable configuration required to provision replacement instances.

The exact replacement behavior depends on the Auto Scaling Group health check configuration, health check grace period, instance protection settings, and applicable operational policies.

Using Elastic Load Balancing health checks in the Auto Scaling Group would allow application-level health failures to participate in replacement decisions.

The screenshots demonstrate successful capacity provisioning and healthy application targets. A controlled instance termination and replacement test is not documented in the available evidence.

---

## 📈 Horizontal Scaling Strategy

### Scaling Out and Scaling In

Cloud applications can generally increase processing capacity through two architectural approaches.

| Scaling Approach | Description | Example |
| --- | --- | --- |
| Vertical Scaling | Increase the Resources of an Existing Server | Upgrade an EC2 Instance Type |
| Horizontal Scaling | Increase the Number of Application Servers | Add EC2 Instances Through Auto Scaling |

For SecureTrack, I selected a horizontal scaling architecture.

Instead of depending on a progressively larger individual application server, the infrastructure supports additional application instances behind a centralized Application Load Balancer.

---

### Scale-Out Scenario

When additional compute capacity is required, a scaling policy or another authorized scaling action can increase the desired capacity of the Auto Scaling Group.

Within the configured capacity boundaries, the group can provision additional application instances using the Launch Template.

```text
Normal Capacity

              Application Load Balancer
                         |
                +--------+--------+
                |                 |
              [EC2]             [EC2]

                         |
                         v

Increased Capacity

              Application Load Balancer
                         |
          +---------+----+----+---------+
          |         |         |         |
        [EC2]     [EC2]     [EC2]     [EC2]
```

This allows application processing capacity to expand without manually configuring each additional server.

---

### Scale-In Scenario

When additional compute capacity is no longer required, an appropriate scaling action can reduce the desired capacity.

```text
Increased Capacity

[EC2] [EC2] [EC2] [EC2]

             |
             v

Reduced Capacity

[EC2] [EC2]
```

The configured minimum capacity of two instances provides the lower scaling boundary for the SecureTrack Auto Scaling Group.

The termination and deregistration process must be coordinated appropriately to minimize disruption to active requests.

---

### Demand-Based Scaling Policy Strategy

The Auto Scaling Group capacity configuration establishes the foundation for dynamic scaling.

Several metrics can be used to support demand-based scaling decisions.

| Scaling Metric | Potential Purpose |
| --- | --- |
| ASGAverageCPUUtilization | Adjust Compute Capacity According to CPU Demand |
| ALBRequestCountPerTarget | Adjust Capacity According to Application Request Volume |
| Network Utilization | Evaluate Network-Intensive Workload Behavior |
| Custom Application Metrics | Support Workload-Specific Scaling Decisions |

A target tracking scaling policy could be introduced to maintain an appropriate utilization level or request volume per application target.

For example, a future configuration could use an average CPU utilization target of 50%.

This value would require validation through workload testing rather than being adopted as a universal production threshold.

The available screenshots confirm the Auto Scaling Group capacity limits and successful instance provisioning.

They do not display a specific demand-based scaling policy or a completed load-induced scale-out and scale-in test.

These behaviors therefore represent supported architectural capabilities and future validation opportunities rather than measured test results.

---

## 🛡️ High Availability and Fault Tolerance Strategy

### Improving Application Resilience

The introduction of multiple application instances across separate Availability Zones significantly improves the resilience potential of the SecureTrack compute architecture.

The initial deployment depended on a single application instance.

The Auto Scaling implementation introduces additional application capacity and provides a mechanism for maintaining the configured desired instance count.

---

### Scenario 1 - Individual EC2 Instance Failure

If one application instance becomes unavailable:

- The Application Load Balancer can identify failed application health checks.
- Under normal routing conditions, traffic can be directed to remaining healthy targets.
- The Auto Scaling Group can replace an unhealthy managed instance according to its configured health evaluation.
- A replacement instance can be provisioned using the standardized Launch Template.
- The new application target can become eligible for traffic after successful initialization and health validation.

This architecture reduces dependency on a single application instance.

---

### Scenario 2 - Availability Zone Failure

If one Availability Zone becomes unavailable, healthy application instances in the remaining Availability Zone can continue receiving requests, provided the supporting infrastructure and application dependencies remain available.

```text
Availability Zone A           Availability Zone B

    [EC2]                           [EC2]
  Unavailable                       Healthy
       X                               |
       |                               |
       +---------------+---------------+
                       |
             Application Load Balancer
                       |
                       v
               Continued Application
                 Traffic Delivery
```

This scenario illustrates the intended resilience behavior of the Multi-AZ application architecture.

Complete service continuity depends on several additional factors:

- Sufficient healthy compute capacity in the remaining zone.
- Load Balancer availability.
- Database availability.
- Consistent application configuration.
- Shared persistent application state.
- Availability of supporting network services.

The single NAT Gateway used in the initial networking architecture also represents a shared outbound connectivity dependency.

For stronger production resilience, independent outbound connectivity per Availability Zone or appropriate VPC endpoints could be considered.

---

### Scenario 3 - Increased Application Demand

If application demand increases, an appropriate scaling policy can increase the desired capacity of the Auto Scaling Group.

Additional instances can then be provisioned from the standardized Launch Template and registered with the Target Group.

The configured maximum capacity of four instances defines the upper scaling boundary for the group.

This supports the architectural objective of horizontal scalability.

The actual performance improvement and scaling response time would need to be measured through controlled load testing.

---

### High Availability Validation Scope

The implementation demonstrates:

- Successful compute deployment across two Availability Zones.
- Multiple running EC2 application instances.
- Successful EC2 infrastructure status checks.
- Successful application health checks.
- An operational Auto Scaling Group at its desired capacity.
- Multiple healthy application targets.

These results establish a strong foundation for application-layer high availability.

A complete production resilience validation would additionally require controlled instance failure testing, Availability Zone failure simulation, database failover testing, and workload-driven scaling tests.

---

## 🗄️ Shared Application State and Database Considerations

### Why Database Consistency Matters When Scaling

Introducing multiple application instances creates an additional architectural requirement.

Each application instance must operate against a consistent application data source.

If application instances maintain separate local SQLite databases, users may receive different application data depending on which instance processes their request.

This would undermine data consistency and the benefits of horizontal application scaling.

The SecureTrack architecture therefore includes Amazon RDS PostgreSQL as the centralized persistent data layer.

---

### Intended Shared Database Architecture

```text
              Application Load Balancer
                         |
               +---------+---------+
               |                   |
               v                   v
         EC2 Instance 1      EC2 Instance 2
               |                   |
               +---------+---------+
                         |
                         v
                Shared RDS PostgreSQL
                         |
                         v
               Centralized Incident Data
```

Using a shared database allows application instances to operate independently of their local storage lifecycle.

The PostgreSQL connectivity and database creation were successfully validated during Phase 4.

[View the PostgreSQL Connectivity Validation](./screenshots/phase4-compute/app-connected-rds.png)

However, the dashboard screenshot captured during Phase 5 displays a local SQLite mode indicator.

For complete shared-data validation, the additional application instances must consistently use the same PostgreSQL configuration and demonstrate that application records remain consistent across targets.

The Auto Scaling health check results confirm application endpoint availability, but they do not independently establish shared database consistency.

---

### Stateless Application Architecture

Horizontal scaling works most effectively when application instances do not independently retain essential persistent application state.

A production-oriented SecureTrack implementation should therefore ensure that:

- Persistent incident records are stored in a shared database.
- Application instances use consistent database connection settings.
- Sensitive credentials are retrieved through an authorized runtime mechanism.
- Application session state is managed consistently.
- Local application storage does not contain essential persistent user data.
- Instance replacement does not result in the loss of centrally stored application records.

This architectural principle allows application instances to become replaceable infrastructure components.

---

## 🔐 Auto Scaling Security Considerations

### Maintaining Security Across Dynamically Provisioned Instances

Introducing additional application instances should not weaken the security controls established during the earlier implementation phases.

The Launch Template references the dedicated application Security Group created during Phase 2.

This allows newly provisioned instances to inherit the intended application network access model.

The security baseline established for the initial application instance includes:

| Security Control | Intended Configuration |
| --- | --- |
| Application Network Placement | Private Application Subnets |
| Public IPv4 Address | Not Required |
| Application Security Group | securetrack-app-sg |
| Authorized Application Traffic | TCP 5000 from the ALB |
| Database Connectivity | PostgreSQL TCP 5432 |
| IAM Role | securetrack-ec2-role |
| Administrative Access | AWS Systems Manager Session Manager |
| Instance Metadata Protection | IMDSv2 Required |
| Credential Management | AWS Secrets Manager |

The initial EC2 deployment confirms the IAM role association and IMDSv2 enforcement.

The Auto Scaling configuration confirms the use of the application Security Group.

Consistent enforcement of the remaining instance-level controls should also be maintained and verified across newly provisioned instances.

---

### Security Benefits of Standardized Provisioning

Reusable infrastructure configurations provide important security advantages:

- Consistent network access controls.
- Reduced manual configuration errors.
- Centralized infrastructure configuration management.
- Improved reproducibility of security settings.
- Reduced configuration differences between application servers.
- Simplified infrastructure updates.
- Improved compatibility with automated security validation.

This demonstrates how infrastructure standardization supports both operational scalability and cloud security.

---

## 💰 Auto Scaling Cost Management

### Balancing Application Availability and Infrastructure Expenditure

Although Auto Scaling provides important operational advantages, additional compute capacity also introduces additional infrastructure costs.

Increasing the number of EC2 instances can increase:

- EC2 instance running costs.
- EBS storage expenditure.
- CPU credit charges where applicable.
- Monitoring and logging costs.
- Network communication costs.
- Application Load Balancer usage.
- Supporting database workload.

The selected Auto Scaling capacity configuration establishes explicit compute capacity boundaries.

| Capacity Configuration | Quantity |
| --- | --- |
| Minimum Managed Capacity | 2 Instances |
| Normal Desired Capacity | 2 Instances |
| Maximum Managed Capacity | 4 Instances |
| Instance Type | t3.micro |

The maximum capacity limits the number of instances that the Auto Scaling Group is configured to manage.

It does not represent an absolute AWS spending limit.

Additional standalone EC2 instances, database resources, Load Balancers, NAT Gateways, storage volumes, and other AWS services can continue generating charges independently.

---

### The Original EC2 Instance Cost Consideration

During the implementation, the original application instance remained available alongside the additional instances.

While retaining the original instance can be useful during migration and validation, it can also introduce unnecessary compute expenditure once the Auto Scaling Group has been successfully established.

A production-oriented transition could involve:

1. Validating the application on the Auto Scaling-managed instances.
2. Confirming shared database consistency.
3. Confirming the desired application capacity.
4. Deregistering the original standalone instance.
5. Terminating the original instance when no longer required.
6. Reviewing associated storage resources.
7. Monitoring application availability after the transition.

This would consolidate application instance lifecycle management within the Auto Scaling Group.

---

### Custom AMI and Snapshot Costs

The custom AMI also introduces associated EBS snapshot storage requirements.

Even after application instances are terminated, retained snapshots may continue generating charges.

Effective infrastructure lifecycle management therefore requires reviewing:

- Unused EC2 instances.
- Unattached EBS volumes.
- Obsolete custom AMIs.
- Unnecessary EBS snapshots.
- Unused Launch Template versions.
- Unnecessary Load Balancer resources.
- Unnecessary database resources.

Launch Templates themselves are configuration resources rather than running application servers, but the infrastructure they reference and provision may generate charges.

These considerations become particularly important for temporary development and portfolio demonstration environments.

Actual infrastructure expenditure and cost monitoring will be discussed in Phase 7.

---

## 📊 Phase 6 - Infrastructure Validation Summary

| Validation Check | Result |
| --- | --- |
| Custom Amazon Machine Image Creation | Successful |
| AMI Name | securetrack-app-ami |
| AMI Status | Available |
| AMI Platform | Linux/UNIX |
| AMI Architecture | x86_64 |
| Root Storage | 8 GiB gp3 |
| EC2 Launch Template Creation | Successful |
| Launch Template | securetrack-launch-template |
| Auto Scaling Group Creation | Successful |
| Auto Scaling Group | securetrack-asg |
| Minimum Capacity | 2 |
| Desired Capacity | 2 |
| Maximum Capacity | 4 |
| Auto Scaling Group Status | At Desired Capacity |
| Additional Application Instances Observed | 2 |
| Total Running Application Instances Observed | 3 |
| Availability Zones Used | 2 |
| EC2 Instance Type | t3.micro |
| EC2 Status Checks | 3/3 Passed per Running Instance |
| Application Target Group | securetrack-tg |
| Total Registered Targets | 3 |
| Healthy Targets | 3 |
| Unhealthy Targets | 0 |
| Healthy Target Ratio at Validation | 100% |
| Dynamic Load-Based Scaling Test | Future Validation |
| Controlled Instance Replacement Test | Future Validation |
| Documentation Screenshots | 6 |

These results demonstrate the successful transition from an individually configured application instance to a standardized, distributed, and scalable compute infrastructure.

---

## 🧠 Key Auto Scaling and Cloud Engineering Lessons

### 1. Load Balancing Alone Does Not Eliminate Single Points of Failure

An Application Load Balancer can provide centralized application access and health monitoring.

However, if only one application instance exists, the application remains dependent on that individual server.

Additional healthy application instances are required to establish application-layer redundancy.

---

### 2. Infrastructure Standardization Reduces Operational Complexity

Manually configuring each server becomes increasingly difficult as infrastructure grows.

Reusable Amazon Machine Images and Launch Templates provide a foundation for consistent and repeatable instance provisioning.

---

### 3. AMIs and Launch Templates Solve Different Problems

An AMI provides the reusable server image.

A Launch Template defines the infrastructure configuration used to provision instances.

Combining both components improves infrastructure reproducibility and enables Auto Scaling integration.

---

### 4. Desired Capacity and Registered Target Count Are Different

The desired capacity of an Auto Scaling Group represents the number of instances the group attempts to maintain.

The number of registered Target Group instances can differ when additional standalone application instances are present.

The SecureTrack deployment illustrates this distinction through a desired Auto Scaling capacity of two instances and three healthy registered application targets.

---

### 5. Multi-AZ Compute Improves Infrastructure Resilience

Distributing application instances across separate Availability Zones reduces dependency on infrastructure located within a single zone.

However, complete application availability also requires resilient supporting services and consistent application state.

---

### 6. EC2 Health and Application Health Must Both Be Validated

Successfully provisioned EC2 instances do not automatically guarantee application availability.

Application-level health checks provide an additional validation mechanism.

The SecureTrack deployment successfully demonstrated both EC2 infrastructure health and Target Group health.

---

### 7. Horizontal Scaling Requires Consistent Application State

Multiple application servers must use a consistent strategy for persistent data and application configuration.

A centralized database provides the foundation for maintaining application data independently of individual compute instance lifecycles.

---

### 8. Auto Scaling Capacity Limits Are Not Scaling Policies

Minimum, desired, and maximum capacity define the operating boundaries of an Auto Scaling Group.

Demand-based scaling requires appropriate policies, metrics, scheduled actions, or other mechanisms that modify the desired capacity.

Configuring an Auto Scaling Group is therefore an important foundation, while dynamic scaling behavior requires additional configuration and validation.

---

### 9. High Availability and Cost Optimization Must Be Balanced

Maintaining additional application instances improves infrastructure redundancy but also increases resource consumption.

Effective architecture design requires balancing availability objectives, application capacity, operational requirements, and infrastructure expenditure.

---

### 10. Infrastructure Automation Begins with Repeatability

Before introducing Terraform, CI/CD pipelines, or advanced deployment automation, the infrastructure must have a consistent and reproducible provisioning model.

The SecureTrack AMI and Launch Template establish an important foundation for this future automation strategy.

---

## ✅ Phase 6 - Auto Scaling Outcomes

At the end of this phase, I had successfully transformed the initial single-instance SecureTrack compute infrastructure into a distributed and standardized application environment.

The implementation achieved the following milestones:

- ✅ Successful creation of a custom SecureTrack Amazon Machine Image.
- ✅ Successful creation of a standardized EC2 Launch Template.
- ✅ Successful deployment of an EC2 Auto Scaling Group.
- ✅ Configuration of a minimum capacity of two instances.
- ✅ Configuration of a desired capacity of two instances.
- ✅ Configuration of a maximum capacity of four instances.
- ✅ Successful provisioning of additional application instances.
- ✅ Distribution of application compute resources across two Availability Zones.
- ✅ Successful EC2 infrastructure status checks.
- ✅ Successful application health validation.
- ✅ Three registered application targets.
- ✅ Three healthy application targets.
- ✅ Zero unhealthy application targets.
- ✅ A 100% healthy target ratio at the time of validation.
- ✅ Establishment of a reusable application server provisioning strategy.
- ✅ Establishment of the foundation for automated instance replacement.
- ✅ Establishment of the foundation for demand-based horizontal scaling.
- ✅ Improved application-layer redundancy.
- ✅ Preparation for future Infrastructure as Code and DevOps automation.

This phase represents a major architectural evolution of SecureTrack.

The infrastructure was no longer limited to an individually provisioned EC2 application instance.

Instead, the project demonstrated a functional multi-instance application delivery environment combining reusable machine images, standardized provisioning, automated compute capacity management, and centralized application traffic distribution.

---

## ⭐ Skills Demonstrated in Phase 6

- Amazon EC2 Auto Scaling.
- Amazon Machine Image Creation.
- Custom Application Image Management.
- EC2 Launch Template Configuration.
- Standardized Infrastructure Provisioning.
- Multi-AZ Compute Architecture.
- Horizontal Scalability Design.
- High Availability Architecture.
- Application Infrastructure Redundancy.
- Automated Compute Capacity Management.
- EC2 Instance Lifecycle Management.
- Application Load Balancer Integration.
- Target Group Registration.
- Application Health Check Validation.
- EC2 Infrastructure Health Validation.
- Fault Tolerance Architecture Design.
- Reusable Server Configuration.
- Infrastructure Configuration Standardization.
- Cloud Infrastructure Security.
- Shared Application State Architecture.
- Compute Capacity Planning.
- Cloud Cost Optimization.
- Infrastructure Troubleshooting.
- DevOps Automation Foundations.
- Infrastructure as Code Preparation.
- Technical Documentation.

---

## 🔄 Transition to Phase 7 - Monitoring & Cost Management

With the Auto Scaling infrastructure successfully established, the SecureTrack project had reached an important architectural milestone.

The infrastructure now combined:

- A dedicated Multi-AZ Virtual Private Cloud.
- Segmented public and private subnets.
- Dedicated Security Groups.
- IAM role-based access management.
- AWS Systems Manager administration.
- AWS Secrets Manager credential storage.
- Amazon RDS PostgreSQL infrastructure.
- Private EC2 application servers.
- An internet-facing Application Load Balancer.
- A functional application Target Group.
- A custom Amazon Machine Image.
- A standardized EC2 Launch Template.
- An operational EC2 Auto Scaling Group.
- Multiple healthy application targets.

However, successfully deploying scalable infrastructure is only one part of cloud engineering.

The infrastructure must also be monitored, its operational behavior must be understood, and its financial impact must be evaluated.

The next challenge was therefore to establish visibility into application infrastructure performance and AWS resource consumption.

Phase 7 focuses on:

- Amazon CloudWatch monitoring.
- EC2 CPU utilization monitoring.
- Application Load Balancer request monitoring.
- Application response time analysis.
- Successful HTTP response monitoring.
- Infrastructure performance observations.
- AWS Cost Management.
- Cost Anomaly Detection.
- Identification of unexpected infrastructure expenditure.
- Resource lifecycle management.
- Infrastructure cleanup considerations.
- Cost optimization lessons.

This marks the transition from infrastructure deployment and scalability implementation to cloud operations, observability, and financial accountability.

---


# Phase 7 - Monitoring & Cost Management: From Infrastructure Deployment to Operational Excellence

## 📊 Phase 7 Overview

After successfully designing, securing, deploying, and scaling the SecureTrack AWS 3-tier infrastructure, the final technical challenge was to establish visibility into its operational behavior and financial impact.

At this stage, the infrastructure consisted of multiple interconnected AWS services supporting networking, security, application execution, database connectivity, load balancing, and automated compute capacity management.

The application infrastructure had successfully reached several important milestones:

- Functional application deployment on private EC2 instances.
- Secure infrastructure administration through AWS Systems Manager.
- Successful PostgreSQL connectivity.
- Public application delivery through an Application Load Balancer.
- Successful recovery from initial application health check failures.
- Multi-AZ application instance provisioning.
- An operational EC2 Auto Scaling Group.
- Three healthy application targets and zero unhealthy targets at validation.

However, successfully deploying cloud infrastructure does not complete the responsibilities of a Cloud or DevOps Engineer.

Infrastructure must also be monitored, maintained, evaluated, and financially controlled throughout its lifecycle.

I therefore focused the final phase of SecureTrack on two complementary operational areas:

- Infrastructure and application delivery monitoring using Amazon CloudWatch.
- Cloud financial management using AWS Cost Management and Cost Anomaly Detection.

This phase allowed me to understand not only whether the infrastructure was functioning, but also how it was consuming resources and generating cloud expenditure.

It represents the transition from infrastructure engineering to cloud operations, observability, and financial accountability.

---

## 🎯 Phase 7 Objectives

The main objectives of this phase were:

- Explore Amazon CloudWatch infrastructure monitoring capabilities.
- Monitor EC2 CPU utilization.
- Observe application request activity.
- Analyze Application Load Balancer performance metrics.
- Monitor successful HTTP responses.
- Understand the relationship between infrastructure health and application behavior.
- Identify potential performance bottlenecks.
- Explore AWS Cost Anomaly Detection.
- Identify unexpected cloud expenditure.
- Analyze the financial impact of individual AWS services.
- Understand persistent infrastructure costs.
- Evaluate resource lifecycle management.
- Establish an infrastructure cleanup strategy.
- Identify future monitoring and cost optimization opportunities.
- Establish a foundation for production-oriented cloud operations.

---

## 🏗️ Monitoring and Cost Management Architecture

The SecureTrack operational monitoring architecture relies on multiple AWS services that provide visibility into different areas of the infrastructure.

| Operational Area | AWS Service | Responsibility |
| --- | --- | --- |
| Compute Monitoring | Amazon CloudWatch | Monitor EC2 resource utilization |
| Application Delivery Monitoring | Amazon CloudWatch | Monitor Load Balancer traffic and responses |
| Application Health | ALB Target Group | Evaluate registered application target health |
| Compute Capacity | EC2 Auto Scaling | Maintain configured application instance capacity |
| Database Monitoring | Amazon RDS / CloudWatch | Provide database performance metrics |
| Financial Visibility | AWS Cost Management | Analyze AWS resource expenditure |
| Unexpected Expenditure | AWS Cost Anomaly Detection | Identify unusual spending patterns |
| Resource Lifecycle | AWS Management Console | Review and manage provisioned infrastructure |

During this phase, I focused directly on EC2 and Application Load Balancer metrics, together with AWS cost anomaly analysis.

The other monitoring capabilities provide additional opportunities for expanding operational visibility.

---

### Operational Monitoring Architecture

```text
                  SecureTrack Infrastructure
                             |
          +------------------+------------------+
          |                  |                  |
          v                  v                  v
   Application ALB       EC2 Instances      Amazon RDS
          |                  |                  |
          |                  |                  |
          +------------------+------------------+
                             |
                             v
                     Amazon CloudWatch
                             |
          +------------------+------------------+
          |                  |                  |
          v                  v                  v
    Infrastructure       Application       Performance
       Metrics              Metrics          Analysis


               AWS Resource Consumption
                             |
                             v
                    AWS Cost Management
                             |
                             v
                   Cost Anomaly Detection
                             |
                             v
                    Financial Analysis
                             |
                             v
                  Resource Optimization
```

This architecture illustrates the complementary roles of operational monitoring and financial monitoring.

CloudWatch provides technical visibility, while AWS Cost Management provides financial visibility.

Together, these capabilities support informed infrastructure management decisions.

---

## 1️⃣ Step 1 - Introducing Amazon CloudWatch

### Moving Beyond Infrastructure Provisioning

Throughout the previous implementation phases, I validated individual AWS resources using their respective management interfaces.

For example:

- EC2 instance status checks confirmed infrastructure health.
- Target Group health checks confirmed application endpoint availability.
- Auto Scaling Group status confirmed that the desired capacity had been reached.
- Amazon RDS reported database availability.
- Flask application logs confirmed successful HTTP responses.

Although these indicators were useful during deployment, operational infrastructure management requires additional visibility over time.

Amazon CloudWatch provides monitoring capabilities that allow infrastructure operators to observe resource utilization, application delivery behavior, and operational trends.

Rather than relying exclusively on individual resource status indicators, I introduced CloudWatch metrics analysis into the SecureTrack operational workflow.

---

### Why Amazon CloudWatch?

Amazon CloudWatch provides a centralized monitoring foundation for AWS infrastructure.

Its capabilities include:

- Infrastructure performance metrics.
- Application delivery metrics.
- Resource utilization monitoring.
- Log collection and analysis.
- Custom application metrics.
- Metric-based alarms.
- Operational dashboards.
- Integration with automated infrastructure actions.
- Historical performance analysis.

During the SecureTrack implementation, I focused on exploring and analyzing the native metrics published by Amazon EC2 and Elastic Load Balancing.

These metrics provided direct visibility into compute utilization and application delivery behavior.

More advanced logging, alerting, and dashboard automation capabilities represent future enhancements to the monitoring architecture.

---

### Monitoring vs. Infrastructure Health Checks

An important distinction is that infrastructure health checks and performance monitoring provide different types of operational information.

| Capability | Health Checks | CloudWatch Metrics |
| --- | --- | --- |
| Primary Purpose | Determine Resource or Target Health | Analyze Operational Behavior |
| Resource Availability | Yes | Through Relevant Metrics |
| CPU Utilization | No | Yes |
| Application Request Activity | Limited | Yes |
| Historical Performance Analysis | Limited | Yes |
| Application Response Time | Not Directly Exposed as a Target Health Trend | Yes |
| Threshold-Based Alerting | Service-Specific | Supported Through Alarms |
| Capacity Planning | Limited | Supported Through Metric Analysis |

Health checks help determine whether infrastructure resources or application targets are functioning according to their configured health requirements.

CloudWatch metrics provide additional information about how those resources behave over time.

Both mechanisms are important for effective cloud operations.

---

## 2️⃣ Step 2 - Monitoring EC2 CPU Utilization

### Understanding Compute Resource Consumption

The initial SecureTrack application was deployed on a `t3.micro` EC2 instance.

Additional instances using the same instance type were subsequently introduced through the Auto Scaling Group.

Although the application infrastructure was functioning successfully, I needed to understand whether the selected compute resources were experiencing significant processing demand.

To investigate this, I explored the EC2 CPU utilization metric available in Amazon CloudWatch.

The selected metric was:

`CPUUtilization`

This metric represents the percentage of allocated EC2 CPU capacity currently being used.

---

### EC2 CPU Utilization Monitoring

![SecureTrack EC2 CPU Utilization Monitoring Using Amazon CloudWatch](./screenshots/phase7-monitoring/cloudwatch-cpu.png)

The CloudWatch screenshot documents CPU utilization for the original SecureTrack EC2 application instance.

The graph provides visibility into compute resource utilization over a selected three-hour monitoring window.

The captured data shows a relatively low level of CPU activity, with a brief increase followed by lower utilization levels.

---

### Observed CPU Utilization

| Parameter | Observed Configuration or Result |
| --- | --- |
| Monitoring Service | Amazon CloudWatch |
| AWS Resource | Amazon EC2 |
| Monitored Instance | securetrack-ec2 |
| Instance Type | t3.micro |
| Metric Namespace | AWS/EC2 |
| Selected Metric | CPUUtilization |
| Measurement Unit | Percent |
| Selected Monitoring Window | 3 Hours |
| Graph Time Zone | UTC |
| Approximate Highest Visible CPU Utilization | 1.79% |
| General CPU Behavior | Low Utilization During Observation |
| Associated Alarm | None Shown |

The highest visible CPU utilization during the captured observation period was approximately 1.79%.

Most subsequent observations remained below 1%.

These results indicate that the monitored instance experienced relatively limited CPU demand during the demonstration period.

They do not represent a large-scale workload test or a comprehensive performance benchmark.

---

### Interpreting CPU Utilization

CPU utilization provides an important starting point for understanding compute resource consumption.

However, CPU usage alone does not determine whether an application infrastructure is correctly sized.

Additional factors must also be considered:

- Application request volume.
- Memory consumption.
- Network utilization.
- Disk performance.
- Database connection activity.
- Application response times.
- Concurrent user activity.
- Workload variability.
- CPU credit consumption for burstable instances.

For SecureTrack, the observed CPU utilization indicated that the original application instance was not experiencing significant CPU saturation during the monitoring period.

This was consistent with the limited demonstration workload.

The result also reinforced the importance of selecting infrastructure capacity according to measured application requirements rather than relying exclusively on theoretical assumptions.

---

### Understanding Burstable EC2 Instances

The SecureTrack infrastructure uses the `t3.micro` instance type.

T3 instances are burstable general-purpose instances designed to provide a baseline level of CPU performance with the ability to temporarily increase CPU utilization when required.

Because these instances use a CPU credit model, a more comprehensive monitoring strategy should also consider:

| CloudWatch Metric | Operational Purpose |
| --- | --- |
| CPUUtilization | Monitor CPU Activity |
| CPUCreditBalance | Monitor Available CPU Credits |
| CPUCreditUsage | Analyze CPU Credit Consumption |
| CPUSurplusCreditBalance | Monitor Surplus Credits Where Applicable |
| CPUSurplusCreditsCharged | Identify Additional CPU Credit Charges Where Applicable |

These additional metrics are particularly useful when burstable instances experience sustained processing demand.

The initial SecureTrack monitoring focused on CPU utilization, while CPU credit analysis represents an opportunity for expanded infrastructure monitoring.

---

### Compute Monitoring and Capacity Planning

Monitoring compute utilization provides a foundation for future capacity planning.

For example:

- Persistently high CPU utilization may indicate insufficient compute capacity.
- Low CPU utilization combined with low memory consumption may indicate opportunities for rightsizing.
- Increasing CPU utilization combined with increasing application response times may indicate a developing performance bottleneck.
- Low CPU utilization combined with slow application responses may suggest that another infrastructure dependency requires investigation.

The objective is not simply to minimize resource utilization.

The objective is to maintain sufficient infrastructure capacity while balancing application performance, availability requirements, and operational expenditure.

---

## 3️⃣ Step 3 - Monitoring Application Load Balancer Metrics

### Understanding Application Delivery Behavior

During Phase 5, I successfully deployed an Application Load Balancer and resolved the initial application health check failures.

During Phase 6, additional application instances were introduced through EC2 Auto Scaling.

Although the final Target Group reported three healthy application targets, this result provided only a point-in-time view of target health.

I also wanted to observe how the Application Load Balancer was processing application requests.

To achieve this, I explored the native Application Load Balancer metrics available in Amazon CloudWatch.

The monitored Load Balancer was:

`securetrack-alb`

---

### Application Load Balancer Monitoring

![SecureTrack Application Load Balancer Metrics Monitoring Using Amazon CloudWatch](./screenshots/phase7-monitoring/cloudwatch-alb.png)

The CloudWatch screenshot documents the monitoring of three Application Load Balancer metrics.

These metrics provide visibility into application request activity, target response time, and successful application responses.

---

### Selected Application Load Balancer Metrics

| Metric | Namespace | Operational Purpose |
| --- | --- | --- |
| RequestCount | AWS/ApplicationELB | Monitor Application Request Activity |
| TargetResponseTime | AWS/ApplicationELB | Analyze Target Response Performance |
| HTTPCode_Target_2XX_Count | AWS/ApplicationELB | Monitor Successful HTTP Responses |

The selected metrics provide complementary views of application delivery behavior.

Rather than evaluating infrastructure performance using a single indicator, I analyzed request activity, response behavior, and successful HTTP communication together.

---

## 4️⃣ Step 4 - Application Request Monitoring

### Understanding RequestCount

The first Application Load Balancer metric selected during this phase was:

`RequestCount`

This metric tracks requests for which the Application Load Balancer was able to select a target.

Monitoring request activity helps infrastructure operators understand workload behavior and changes in application demand.

---

### Why Request Monitoring Matters

Application traffic monitoring can help identify:

- Changes in application demand.
- Periods of increased request activity.
- Periods of reduced application usage.
- Potential traffic spikes.
- Workload growth patterns.
- Capacity planning requirements.
- Unexpected request behavior.

The captured CloudWatch graph shows observable request activity during the selected monitoring period.

Several changes in the request metric are visible, indicating variations in application traffic during the demonstration.

However, the captured graph does not establish the exact number of application users, total unique visitors, or maximum supported application throughput.

These measurements would require additional traffic analysis and controlled workload testing.

---

### Request Monitoring and Auto Scaling

Application request metrics can also support future Auto Scaling strategies.

For example, an Auto Scaling target tracking policy can use:

`ALBRequestCountPerTarget`

This predefined metric provides a request-based scaling mechanism for application instances behind an Application Load Balancer.

As application demand increases, an appropriate scaling policy can increase the desired compute capacity within the configured Auto Scaling limits.

When demand decreases, the infrastructure can reduce capacity according to its scaling configuration.

For SecureTrack, the configured Auto Scaling boundaries were:

| Capacity Parameter | Configuration |
| --- | --- |
| Minimum Capacity | 2 Instances |
| Desired Capacity | 2 Instances |
| Maximum Capacity | 4 Instances |

The CloudWatch monitoring implementation establishes a foundation for future metric-driven scaling policies.

The captured evidence confirms metric availability and Auto Scaling capacity configuration, rather than a completed traffic-driven scaling test.

---

## 5️⃣ Step 5 - Application Response Time Monitoring

### Understanding TargetResponseTime

Another important Application Load Balancer metric explored during this phase was:

`TargetResponseTime`

This metric measures the elapsed time between the Load Balancer sending a request to a target and the target beginning to send its response headers.

It provides useful insight into backend application responsiveness.

Response time monitoring is particularly important because an application can remain available while its performance gradually deteriorates.

---

### Application Response Time Dependencies

Application response time can be influenced by multiple infrastructure and application components.

```text
Incoming HTTP Request
          |
          v
Application Load Balancer
          |
          v
EC2 Application Instance
          |
          v
Python / Flask Processing
          |
          v
Database or Supporting Services
          |
          v
Application Response
          |
          v
Application Load Balancer
          |
          v
End User
```

Potential response time dependencies include:

- Application processing logic.
- CPU availability.
- Memory availability.
- Python application worker configuration.
- Database query performance.
- Database connection management.
- Network communication.
- External service dependencies.
- Concurrent application workload.

Monitoring response time therefore provides an additional perspective beyond infrastructure availability.

---

### Observed Application Response Behavior

The captured CloudWatch graph shows low visible response time values during the selected demonstration window.

The application was processing requests without an obvious sustained increase in the displayed response time series.

However, the graph combines multiple metrics with different measurement units.

Consequently, the screenshot alone is not sufficient to establish an exact average latency, maximum latency, or percentile-based application performance result.

For a more comprehensive performance evaluation, I would introduce dedicated response time graphs and analyze the appropriate CloudWatch statistics.

---

### Future Latency Monitoring Strategy

| Statistic | Purpose |
| --- | --- |
| Average | Observe Typical Response Time |
| Maximum | Identify the Highest Observed Response Time |
| p50 | Evaluate Median Response Time |
| p95 | Analyze Higher-Latency Requests |
| p99 | Identify Tail-Latency Behavior |

Percentile-based response time monitoring can provide a more representative understanding of application performance than averages alone.

For example, a low average response time can conceal a smaller number of significantly slower requests.

A future production-oriented SecureTrack deployment would therefore benefit from dedicated latency monitoring and defined application performance objectives.

---

## 6️⃣ Step 6 - Monitoring Successful HTTP Responses

### Understanding HTTPCode_Target_2XX_Count

The third Application Load Balancer metric explored during this phase was:

`HTTPCode_Target_2XX_Count`

This metric tracks HTTP 2xx response codes generated by registered application targets.

Successful HTTP responses provide an important operational indicator that application requests are reaching backend targets and receiving successful responses.

---

### Understanding HTTP Response Categories

| HTTP Status Category | Meaning | Example |
| --- | --- | --- |
| 2xx | Successful Response | 200 OK |
| 3xx | Redirection | 301 Moved Permanently |
| 4xx | Client-Side Error | 404 Not Found |
| 5xx | Server-Side Error | 500 Internal Server Error |

During Phase 5, the Flask application logs demonstrated successful HTTP 200 responses after the initial health check troubleshooting.

[View the Successful Flask HTTP Responses](./screenshots/phase5-load-balancing/flask-running-health-checks.png)

The CloudWatch metric provides an additional monitoring perspective by exposing successful target responses observed through the Application Load Balancer.

---

### Successful Application Response Monitoring

The selected CloudWatch graph contains observations for successful target-generated HTTP 2xx responses.

This is consistent with the previously validated functional application delivery architecture.

The monitoring results provide evidence that:

- The Application Load Balancer was observing application request activity.
- Registered backend targets were generating successful HTTP responses.
- Target response time metrics were available for analysis.
- Application delivery behavior could be monitored over time.

These observations complement the previously established application health validation.

However, successful HTTP 2xx responses alone do not demonstrate that every application feature operated correctly or that all requests succeeded throughout the observation period.

A complete application reliability analysis would also require error metrics and application-level validation.

---

### Future HTTP Error Monitoring

A more comprehensive monitoring configuration should include:

| CloudWatch Metric | Operational Purpose |
| --- | --- |
| HTTPCode_Target_2XX_Count | Monitor Successful Application Responses |
| HTTPCode_Target_4XX_Count | Monitor Client Errors Returned by Targets |
| HTTPCode_Target_5XX_Count | Monitor Application Server Errors |
| HTTPCode_ELB_4XX_Count | Monitor Client Errors Generated by the ALB |
| HTTPCode_ELB_5XX_Count | Monitor Server-Side Errors Generated by the ALB |
| HealthyHostCount | Monitor Healthy Application Targets |
| UnHealthyHostCount | Monitor Unhealthy Application Targets |
| TargetConnectionErrorCount | Identify Backend Connection Failures |

Analyzing these metrics together would provide stronger visibility into application availability and operational reliability.

It would also help distinguish application-generated errors from infrastructure-level errors.

---

## 7️⃣ Step 7 - Establishing a Monitoring and Troubleshooting Strategy

### Correlating Infrastructure and Application Metrics

One of the most important lessons during this phase was that individual monitoring metrics should not be interpreted independently.

Cloud infrastructure behavior is influenced by multiple interconnected components.

For example, an increase in application response time may be caused by:

- High CPU utilization.
- Insufficient memory.
- Database performance limitations.
- Network communication issues.
- Application process failures.
- Increased application demand.
- Inefficient application logic.

A structured monitoring strategy therefore requires correlation between infrastructure, application delivery, and database metrics.

---

### Operational Troubleshooting Scenarios

| Observed Condition | Potential Investigation Area |
| --- | --- |
| High CPU and Increasing Response Time | Compute Capacity |
| Low CPU and Increasing Response Time | Database or Application Dependencies |
| Increasing Requests and Stable Response Time | Application Capacity Appears Sufficient During Observation |
| Increasing Target 5xx Responses | Backend Application Errors |
| Increasing ELB 5xx Responses | Load Balancer or Backend Connectivity Issues |
| Increasing Unhealthy Target Count | Application Process or Network Configuration |
| High Database CPU Utilization | Database Workload and Query Performance |
| Increasing Database Connections | Connection Management and Database Capacity |

These scenarios represent an operational investigation framework.

They are not presented as additional incidents observed during the SecureTrack deployment.

The objective is to establish a structured methodology for diagnosing future infrastructure and application performance issues.

---

### Monitoring Architecture Evolution

```text
Infrastructure Event
         |
         v
CloudWatch Metric Observation
         |
         v
Operational Pattern Identified
         |
         v
Metric Correlation
         |
         v
Infrastructure Investigation
         |
         v
Application or Resource Diagnosis
         |
         v
Corrective Action
         |
         v
Post-Resolution Validation
```

This approach extends the troubleshooting methodology previously applied during the Application Load Balancer health check incident.

Rather than making infrastructure changes without sufficient information, monitoring provides evidence that can support more informed operational decisions.

---

## 8️⃣ Step 8 - Future CloudWatch Alarms and Operational Dashboards

### Moving from Manual Monitoring to Proactive Monitoring

The initial SecureTrack implementation focused on exploring CloudWatch metrics and understanding infrastructure behavior.

However, manually inspecting monitoring graphs is not sufficient for maintaining a production-oriented environment.

Infrastructure operators need mechanisms that can identify abnormal behavior and notify the appropriate administrators.

Amazon CloudWatch Alarms provides a foundation for threshold-based operational monitoring.

---

### Proposed CloudWatch Alarm Configuration

The following alarm configuration represents a potential future monitoring baseline for SecureTrack.

| Monitored Metric | Illustrative Alarm Condition | Operational Purpose |
| --- | --- | --- |
| CPUUtilization | Above 70% for 15 Minutes | Identify Sustained Compute Demand |
| UnHealthyHostCount | At Least 1 for 5 Minutes | Identify Unhealthy Application Targets |
| HealthyHostCount | Below 2 for 5 Minutes | Identify Reduced Application Redundancy |
| TargetResponseTime | p95 Above 1 Second for 5 Minutes | Identify Application Latency Issues |
| Target HTTP 5xx Rate | Above 5% with Sufficient Request Volume | Identify Application Errors |
| ELB HTTP 5xx Count | Above 0 During Repeated Evaluation Periods | Investigate Load Balancer Errors |
| RDS CPUUtilization | Above 80% for 15 Minutes | Identify Database Processing Pressure |
| RDS FreeStorageSpace | Below 20% of Allocated Storage | Identify Storage Capacity Risk |

These thresholds are illustrative starting points.

Actual production alarm thresholds should be selected according to workload characteristics, historical metrics, operational requirements, and defined service objectives.

Percentage-based error rates and storage thresholds may require CloudWatch metric math or custom metrics.

The available CloudWatch screenshots show metric exploration without associated alarms.

Therefore, these configurations are documented as future improvements rather than completed implementation milestones.

---

### Proposed Notification Architecture

```text
AWS Infrastructure
         |
         v
Amazon CloudWatch Metrics
         |
         v
CloudWatch Alarm
         |
         v
Threshold Condition Detected
         |
         v
Amazon SNS
         |
         v
Operational Notification
         |
         v
Infrastructure Administrator
         |
         v
Incident Investigation
```

This proposed architecture would allow infrastructure operators to receive notifications when predefined operational conditions are detected.

It would reduce dependency on continuous manual monitoring and establish a foundation for proactive infrastructure management.

---

### Proposed CloudWatch Dashboard

A future centralized SecureTrack operational dashboard could include:

- EC2 CPU utilization.
- EC2 CPU credit balance.
- EC2 memory utilization through the CloudWatch Agent.
- Application request activity.
- Average and percentile-based response times.
- Successful HTTP responses.
- Application and Load Balancer HTTP errors.
- Healthy and unhealthy application targets.
- Auto Scaling Group desired capacity.
- Auto Scaling Group in-service instance count.
- Amazon RDS CPU utilization.
- Amazon RDS database connections.
- Amazon RDS available storage.

A centralized dashboard would provide a consolidated operational view of the SecureTrack infrastructure.

This would be particularly valuable as the project evolves toward automated infrastructure deployment and more comprehensive application monitoring.

---

## 9️⃣ Step 9 - AWS Cost Management and Financial Visibility

### Understanding the Financial Impact of Cloud Infrastructure

After exploring the operational behavior of the SecureTrack infrastructure, I turned my attention to its financial impact.

Cloud infrastructure engineering requires more than selecting services and establishing technical functionality.

Every architectural decision can introduce financial consequences.

For SecureTrack, the infrastructure included multiple potentially billable AWS resources:

- Amazon EC2 instances.
- Amazon EBS volumes.
- Amazon EBS snapshots.
- Custom Amazon Machine Images.
- Application Load Balancers.
- NAT Gateway infrastructure.
- Public IPv4 addresses.
- Amazon RDS PostgreSQL.
- AWS Secrets Manager.
- CloudWatch monitoring and logging.

Although individual resources may appear relatively inexpensive, their combined expenditure can increase over time.

This is particularly important in temporary development and demonstration environments where infrastructure may remain provisioned after testing has been completed.

---

### Understanding the Cloud Financial Management Approach

Cloud financial management involves several complementary activities.

| Financial Management Area | Purpose |
| --- | --- |
| Cost Visibility | Understand Resource Expenditure |
| Cost Allocation | Associate Expenditure with Projects or Environments |
| Cost Anomaly Detection | Identify Unexpected Spending Patterns |
| Budget Management | Establish Financial Thresholds and Notifications |
| Resource Optimization | Reduce Unnecessary Resource Consumption |
| Rightsizing | Align Resource Capacity with Actual Requirements |
| Resource Lifecycle Management | Remove Infrastructure That Is No Longer Required |

During SecureTrack, I focused on understanding unexpected expenditure through AWS Cost Anomaly Detection and identifying resource lifecycle optimization opportunities.

---

## 🔟 Step 10 - AWS Cost Anomaly Detection Analysis

### Investigating Unexpected Infrastructure Expenditure

To better understand AWS resource consumption, I explored AWS Cost Anomaly Detection.

AWS Cost Anomaly Detection helps identify unusual changes in cloud expenditure relative to expected spending patterns.

Rather than relying exclusively on fixed financial thresholds, anomaly detection can identify spending behavior that differs from established cost patterns.

This provides an additional financial monitoring mechanism for cloud infrastructure operators.

---

### Recorded Cost Anomaly Detection Results

During the implementation, the financial report provided the following observations.

| Financial Indicator | Recorded Value |
| --- | --- |
| Cost Anomalies Detected During the Reported Month | 4 |
| Total Reported Anomaly Impact | $2.94 USD |
| Reported Total Spend | $3.30 USD |
| Largest Identified Anomaly Contributor | Amazon EBS |

These figures were recorded during the original project cost analysis.

They represent the reported financial observations rather than a projected monthly operating cost for the complete SecureTrack architecture.

The original billing screenshots are not included in the current repository documentation.

---

### Cost Anomaly Breakdown by AWS Service

| AWS Service | Reported Anomaly Impact | Share of Total Impact |
| --- | ---: | ---: |
| Amazon Elastic Block Store (EBS) | $2.48 | 84.35% |
| Amazon Virtual Private Cloud (VPC) | $0.27 | 9.18% |
| Amazon Relational Database Service (RDS) | $0.17 | 5.78% |
| AWS Secrets Manager | $0.02 | 0.68% |
| **Total** | **$2.94** | **Approximately 100%** |

An additional Amazon EBS anomaly of $0.08 was also observed in the historical anomaly information.

This historical observation is documented separately because its relationship to the reported $2.94 aggregate was not independently established.

It is therefore not added again to the total anomaly impact.

---

### Financial Impact Distribution

```text
Amazon EBS           $2.48  |█████████████████████████| 84.35%
Amazon VPC           $0.27  |███                      |  9.18%
Amazon RDS           $0.17  |██                       |  5.78%
AWS Secrets Manager  $0.02  |▏                        |  0.68%

Total Anomaly Impact: $2.94 USD
```

The financial breakdown identifies Amazon EBS as the largest contributor to the reported anomaly impact.

This was an important observation because the financial impact associated with storage resources was significantly greater than that associated with the other identified services.

---

### Understanding Anomaly Impact vs. Total Expenditure

An important distinction in AWS financial management is that anomaly impact and total expenditure do not represent the same financial measurement.

| Financial Measurement | Meaning |
| --- | --- |
| Total Spend | Reported Expenditure Within the Relevant Reporting Scope |
| Expected Spend | Estimated Expenditure Based on Expected Cost Patterns |
| Anomaly Impact | Unexpected Expenditure Associated with an Identified Anomaly |
| Service-Level Impact | Reported Financial Contribution of an Individual Service |

The reported $2.94 anomaly impact should not be interpreted as the complete infrastructure cost.

Similarly, the reported $3.30 total spend should not be presented as the expected cost of operating the complete SecureTrack architecture for an entire month.

A comprehensive monthly infrastructure estimate would require resource-specific pricing, running durations, storage consumption, deployment configuration, and workload assumptions.

---

## 1️⃣1️⃣ Step 11 - Investigating Persistent Infrastructure Costs

### The Hidden Cost of Cloud Resources

One of the most valuable lessons from the financial analysis was that AWS expenditure is not limited to running EC2 instances.

Cloud infrastructure consists of multiple independently managed resources.

Stopping or terminating one resource does not necessarily remove every associated resource.

For example, terminating an EC2 instance does not automatically guarantee the removal of all associated EBS volumes, custom AMIs, and snapshots.

This distinction becomes particularly important when creating reusable infrastructure components.

During Phase 6, I created a custom Amazon Machine Image named:

`securetrack-app-ami`

The AMI references an underlying EBS snapshot.

[View the SecureTrack Custom AMI](./screenshots/phase6-auto-scaling/ami-created.png)

Even when the application instances are no longer required, retained storage resources may continue generating expenditure.

---

### Amazon EBS Cost Considerations

Amazon Elastic Block Store can generate charges through several resource types.

| EBS Resource | Potential Cost Behavior |
| --- | --- |
| Attached EBS Volume | Storage Charges While Provisioned |
| Unattached EBS Volume | Storage Charges May Continue |
| EBS Snapshot | Snapshot Storage Charges |
| Custom EBS-Backed AMI | Associated Snapshot Storage Charges |
| Provisioned Additional IOPS | Additional Charges Where Applicable |
| Provisioned Additional Throughput | Additional Charges Where Applicable |

The identified Amazon EBS anomaly reinforced the importance of reviewing storage resources independently of EC2 instance running status.

However, the anomaly report alone does not establish which specific EBS volume or snapshot caused the financial anomaly.

Resource-level investigation would be required to determine the exact source.

---

### Amazon VPC Cost Considerations

Although creating a VPC and its basic network segmentation does not independently represent the complete network expenditure, supporting network services can generate charges.

For SecureTrack, these considerations include:

- NAT Gateway running time.
- NAT Gateway data processing.
- Public IPv4 address usage.
- Applicable data transfer.
- VPC endpoints if introduced in future implementations.

During Phase 1, I selected a single NAT Gateway to provide outbound connectivity for the private application subnets.

This decision reduced the number of NAT Gateway resources required for the initial demonstration environment.

However, it also introduced a shared outbound connectivity dependency across the application Availability Zones.

This demonstrates the relationship between infrastructure resilience and financial optimization.

---

### Amazon RDS Cost Considerations

Amazon RDS introduces independent database infrastructure expenditure.

Potential database costs include:

- Database instance running time.
- Provisioned database storage.
- Backup and snapshot storage.
- Additional performance-related charges where applicable.
- Multi-AZ deployment resources when enabled.
- Applicable data transfer.

The SecureTrack database instance was created using the following instance class:

`db.m7g.large`

[View the Amazon RDS PostgreSQL Configuration](./screenshots/phase3-database/rds-instance.png)

While this configuration supported the database deployment, a production-oriented rightsizing decision should be based on measured database requirements.

For a low-traffic demonstration environment, evaluating a smaller database instance class may provide an opportunity for cost reduction.

Such a decision would require consideration of database memory requirements, CPU utilization, connection activity, storage performance, and availability requirements.

---

### AWS Secrets Manager Cost Considerations

AWS Secrets Manager provides centralized sensitive credential storage.

Although the financial impact observed during SecureTrack was relatively small, stored secrets can continue generating charges independently of application instance availability.

Relevant expenditure may include:

- Stored secrets.
- API requests.
- Supporting encryption services where applicable.
- Secret rotation infrastructure where configured.

Removing application servers does not automatically remove the secrets associated with those servers.

Effective cloud resource management therefore requires reviewing secret lifecycle requirements separately from compute lifecycle requirements.

---

## 1️⃣2️⃣ Step 12 - Infrastructure Cleanup and Resource Lifecycle Management

### Closing the Cloud Infrastructure Lifecycle

Temporary cloud environments can continue generating expenditure after development, validation, or documentation activities have been completed.

This reinforced the importance of defining a resource cleanup strategy for SecureTrack.

The cleanup review focused on identifying resources that could remain billable after the application demonstration.

Rather than treating infrastructure cleanup as a simple EC2 termination operation, I considered the complete architecture and the dependencies between its resources.

---

### Recommended Infrastructure Cleanup Sequence

```text
Preserve Required Application Data
                  |
                  v
Preserve Source Code and Documentation
                  |
                  v
Review Backup and Snapshot Requirements
                  |
                  v
Disable or Remove Auto Scaling Capacity
                  |
                  v
Terminate Unnecessary EC2 Instances
                  |
                  v
Remove Unnecessary Load Balancer Resources
                  |
                  v
Remove Unnecessary Database Infrastructure
                  |
                  v
Review Custom AMIs and EBS Snapshots
                  |
                  v
Remove Unattached EBS Volumes
                  |
                  v
Remove Unnecessary NAT Gateway Resources
                  |
                  v
Release Unnecessary Public IPv4 Resources
                  |
                  v
Review Secrets and Monitoring Resources
                  |
                  v
Remove Remaining Unnecessary Network Resources
                  |
                  v
Verify Subsequent AWS Expenditure
```

The exact cleanup process depends on resource dependencies, data retention requirements, and whether the infrastructure must remain available for future demonstrations.

Required data and backups must be preserved before destructive resource operations are performed.

---

### Resource Cleanup Checklist

| AWS Resource | Cleanup or Lifecycle Consideration |
| --- | --- |
| Auto Scaling Group | Reduce or Remove Capacity to Prevent Unwanted Replacement Instances |
| EC2 Instances | Terminate Instances No Longer Required |
| Target Group | Deregister Targets and Remove Unnecessary Configuration |
| Application Load Balancer | Remove Unused Load Balancer Resources |
| Launch Template | Remove Obsolete Configurations After Dependencies Are Removed |
| Custom AMI | Deregister Unnecessary Machine Images |
| EBS Snapshots | Delete Unnecessary Snapshots After Checking Dependencies |
| EBS Volumes | Remove Unattached Volumes That Are No Longer Required |
| Amazon RDS | Preserve Required Data Before Deleting Unnecessary Database Instances |
| RDS Snapshots | Review Backup Retention Requirements |
| NAT Gateway | Remove Unnecessary NAT Resources |
| Elastic IP Addresses | Release Addresses That Are No Longer Required |
| AWS Secrets Manager | Review and Remove Secrets That Are No Longer Needed |
| CloudWatch Logs | Review Log Retention and Storage Requirements |
| VPC Resources | Remove Remaining Unnecessary Network Infrastructure |

This checklist documents the resource lifecycle considerations established during the project.

It is not intended to claim that every listed deletion operation was independently captured or verified.

---

### Why Auto Scaling Must Be Considered During Cleanup

An important operational consideration is that terminating an EC2 instance managed by an Auto Scaling Group may not reduce the infrastructure's desired capacity.

The Auto Scaling Group can interpret the termination as a capacity reduction and provision a replacement instance.

```text
Managed EC2 Instance Terminated
                 |
                 v
Auto Scaling Detects Reduced Capacity
                 |
                 v
Desired Capacity Has Not Changed
                 |
                 v
Replacement Instance Provisioned
                 |
                 v
Compute Expenditure Continues
```

Consequently, removing a temporary Auto Scaling environment requires reviewing the group's capacity configuration or deleting the group when appropriate.

This demonstrates the importance of understanding automated infrastructure behavior before performing resource cleanup.

---

### Post-Cleanup Financial Verification

Infrastructure cleanup should be followed by financial verification.

A complete verification process would include:

- Reviewing remaining running EC2 instances.
- Reviewing unattached EBS volumes.
- Reviewing retained EBS snapshots.
- Reviewing custom AMIs.
- Reviewing active NAT Gateways.
- Reviewing public IPv4 resources.
- Reviewing active Amazon RDS instances.
- Reviewing retained database backups.
- Reviewing AWS Secrets Manager resources.
- Reviewing subsequent AWS billing data.

AWS billing information may not reflect resource changes immediately.

Financial verification should therefore account for billing data availability and reporting delays.

The objective is to ensure that infrastructure expenditure is consistent with the remaining operational requirements.

---

## 💰 FinOps and Future Cost Optimization Strategy

### Balancing Cost, Availability, and Performance

Cloud financial optimization does not simply mean selecting the least expensive infrastructure configuration.

It requires balancing multiple architectural requirements:

- Application performance.
- Infrastructure reliability.
- Security.
- Operational maintainability.
- Scalability.
- Data protection.
- Financial sustainability.

The SecureTrack architecture introduced several decisions that demonstrate these trade-offs.

---

### Architecture Cost Optimization Opportunities

| Infrastructure Component | Existing Implementation | Potential Optimization |
| --- | --- | --- |
| EC2 Compute | t3.micro | Evaluate Rightsizing Using Actual Workload Metrics |
| Auto Scaling | Minimum 2, Maximum 4 | Introduce Workload-Based Scaling Policies |
| Original EC2 Instance | Retained During Scaling Validation | Remove After Managed Instances Are Fully Validated |
| Amazon RDS | db.m7g.large | Evaluate Smaller Instance Classes Based on Database Demand |
| NAT Gateway | Single NAT Gateway | Evaluate VPC Endpoints and Resilience Requirements |
| EBS Storage | gp3-Based Application Image | Remove Unnecessary Volumes and Snapshots |
| Custom AMIs | Reusable Application Image | Establish Image Retention Policies |
| Application Load Balancer | Internet-Facing Multi-AZ ALB | Remove When Demonstration Infrastructure Is Not Required |
| Secrets Manager | Centralized Database Secret | Remove Obsolete Secrets and Evaluate API Usage |
| CloudWatch | Native AWS Metrics | Configure Appropriate Log Retention and Alarm Coverage |
| Infrastructure Provisioning | Manual AWS Console Deployment | Introduce Terraform-Based Lifecycle Management |

These optimization opportunities represent architectural improvements identified during the implementation.

They should be evaluated against the operational requirements of the intended environment.

---

### Proposed Resource Tagging Strategy

Resource tagging is another important component of cloud financial management.

A consistent tagging strategy would make it easier to identify SecureTrack resources and associate expenditure with the appropriate project or environment.

| Tag Key | Proposed Value |
| --- | --- |
| Project | SecureTrack |
| Environment | Development |
| Application | SecureTrack |
| ManagedBy | Manual |
| Owner | Cloud Engineering |
| CostCenter | Portfolio |
| Component | Networking / Compute / Database / Monitoring |

When transitioning the infrastructure to Terraform, the `ManagedBy` tag could be updated accordingly.

A consistent tagging strategy would support:

- Resource identification.
- Cost allocation.
- Infrastructure ownership.
- Environment separation.
- Automated resource management.
- Operational accountability.
- Infrastructure cleanup.

This represents a proposed enhancement rather than a fully verified tagging implementation across all deployed resources.

---

### Proposed AWS Budget Configuration

To complement cost anomaly detection, a future SecureTrack deployment could introduce AWS Budgets.

For example, a temporary demonstration environment could use an illustrative monthly budget of $20.

| Budget Notification | Threshold | Example Amount |
| --- | ---: | ---: |
| Early Spending Notification | 50% | $10 |
| Increased Spending Warning | 80% | $16 |
| Budget Threshold Notification | 100% | $20 |

This illustrative budget is intended to demonstrate financial monitoring configuration.

It is not a monthly cost estimate for operating the complete SecureTrack architecture continuously.

Actual budget thresholds should be established after evaluating the selected infrastructure configuration and its expected running duration.

AWS Budgets can provide spending notifications, but a budget notification alone does not automatically stop all AWS resource expenditure.

Additional actions or resource lifecycle automation would be required.

---

### Cost Anomaly Detection vs. AWS Budgets

| Capability | Cost Anomaly Detection | AWS Budgets |
| --- | --- | --- |
| Identify Unexpected Spending Patterns | Yes | Not Its Primary Purpose |
| Monitor Defined Spending Thresholds | Through Anomaly Impact Configuration | Yes |
| Evaluate Spending Against Expected Patterns | Yes | Different Budget-Based Approach |
| Support Financial Notifications | Yes | Yes |
| Support Proactive Cost Awareness | Yes | Yes |

Both services provide complementary financial management capabilities.

Cost Anomaly Detection helps identify unusual expenditure, while AWS Budgets helps monitor spending against defined financial expectations.

Combining these capabilities would improve the financial governance of future SecureTrack environments.

---

## 📊 Phase 7 - Operational Validation Summary

| Validation Area | Result |
| --- | --- |
| Amazon CloudWatch Exploration | Successful |
| EC2 CPU Utilization Monitoring | Successful |
| CPUUtilization Metric | Observed |
| Approximate Highest Visible CPU Utilization | 1.79% |
| Application Load Balancer Monitoring | Successful |
| RequestCount Metric | Observed |
| TargetResponseTime Metric | Observed |
| HTTPCode_Target_2XX_Count Metric | Observed |
| Application Request Activity | Observed |
| Successful HTTP Responses | Observed |
| Target Response Time Metrics | Available |
| AWS Cost Anomaly Detection Analysis | Performed |
| Reported Cost Anomalies | 4 |
| Reported Anomaly Impact | $2.94 USD |
| Reported Total Spend | $3.30 USD |
| Largest Reported Anomaly Contributor | Amazon EBS |
| Resource Lifecycle Analysis | Performed |
| Infrastructure Cleanup Strategy | Established |
| CloudWatch Alarms | Future Enhancement |
| Centralized Operational Dashboard | Future Enhancement |
| Automated Cost Management | Future Enhancement |
| Documentation Screenshots | 2 |

These results demonstrate that the SecureTrack implementation progressed beyond infrastructure deployment and included operational monitoring and financial analysis.

---

## 🧠 Key Monitoring and Cost Management Lessons

### 1. Infrastructure Deployment Is Only the Beginning

Successfully provisioning AWS resources does not complete the infrastructure engineering lifecycle.

Cloud infrastructure must also be monitored, maintained, optimized, and eventually decommissioned when no longer required.

---

### 2. Resource Availability and Resource Performance Are Different

A running EC2 instance or healthy application target does not necessarily establish that an application is performing optimally.

Performance metrics provide additional insight into how infrastructure behaves under observed workload conditions.

---

### 3. Multiple Metrics Provide Stronger Operational Visibility

CPU utilization alone does not explain application behavior.

Combining compute metrics, application request activity, response times, and HTTP response codes provides a stronger foundation for infrastructure troubleshooting.

---

### 4. Low CPU Utilization Does Not Automatically Justify Rightsizing

The observed CPU utilization was relatively low during the SecureTrack demonstration.

However, infrastructure rightsizing must also consider memory consumption, workload variability, network activity, database requirements, and availability objectives.

---

### 5. Successful HTTP Responses Are Useful Operational Indicators

Application response codes provide visibility into application delivery behavior.

However, successful HTTP responses should be evaluated together with error rates, response times, and application-specific functional monitoring.

---

### 6. Monitoring Establishes a Foundation for Automated Scaling

CloudWatch metrics can support future demand-based Auto Scaling policies.

Metric-driven capacity management requires an appropriate scaling strategy and controlled workload validation.

---

### 7. Cloud Infrastructure Can Generate Costs Without Active Application Usage

A provisioned resource may continue generating expenditure even when an application receives little or no user traffic.

Storage volumes, snapshots, NAT Gateways, database instances, Load Balancers, public IPv4 addresses, and stored secrets may generate charges independently of active application usage.

---

### 8. Terminating EC2 Instances Does Not Necessarily Eliminate All Costs

Associated storage resources may remain after an instance is terminated.

Auto Scaling may also provision replacement instances if its desired capacity remains unchanged.

Cloud resource lifecycle management must therefore account for infrastructure dependencies.

---

### 9. Financial Monitoring Is an Engineering Responsibility

Cloud financial management should not be treated exclusively as an administrative or accounting responsibility.

Architectural decisions directly influence infrastructure expenditure.

Understanding financial implications is therefore an important component of professional cloud engineering.

---

### 10. Cost Anomaly Detection and Budget Monitoring Are Complementary

Unexpected expenditure and predefined budget thresholds represent different financial monitoring objectives.

Combining cost anomaly analysis, budgets, tagging, and resource lifecycle management provides a stronger financial governance foundation.

---

### 11. Automation Improves Operational Consistency

Manual resource provisioning and cleanup can introduce inconsistencies and unnecessary expenditure.

Infrastructure as Code can provide a more reproducible mechanism for provisioning, updating, and removing infrastructure environments.

---

### 12. High Availability Must Be Balanced Against Cost

Additional application instances, database redundancy, and resilient network services can improve infrastructure availability.

However, these architectural decisions also influence operational expenditure.

The appropriate balance depends on business requirements, application criticality, expected workload, and financial constraints.

---

## ✅ Phase 7 - Monitoring & Cost Management Outcomes

At the end of this phase, I had successfully explored the operational and financial behavior of the SecureTrack AWS infrastructure.

The implementation achieved the following milestones:

- ✅ Successful exploration of Amazon CloudWatch monitoring.
- ✅ Successful EC2 CPU utilization monitoring.
- ✅ Analysis of compute resource utilization.
- ✅ Successful Application Load Balancer metric exploration.
- ✅ Monitoring of application request activity.
- ✅ Monitoring of target response time.
- ✅ Monitoring of successful HTTP responses.
- ✅ Identification of future application error monitoring requirements.
- ✅ Exploration of metric-driven Auto Scaling opportunities.
- ✅ Successful analysis of AWS Cost Anomaly Detection information.
- ✅ Identification of four reported cost anomalies.
- ✅ Analysis of $2.94 in reported anomaly impact.
- ✅ Identification of Amazon EBS as the largest reported anomaly contributor.
- ✅ Identification of persistent infrastructure expenditure risks.
- ✅ Establishment of resource lifecycle management considerations.
- ✅ Establishment of an infrastructure cleanup strategy.
- ✅ Identification of future infrastructure rightsizing opportunities.
- ✅ Identification of future CloudWatch alarm requirements.
- ✅ Establishment of a foundation for cloud financial governance.

This phase completed the initial operational evaluation of the SecureTrack architecture.

The project was no longer limited to infrastructure design, deployment, and scalability.

It also incorporated monitoring, operational analysis, financial awareness, and infrastructure lifecycle management.

---

## ⭐ Skills Demonstrated in Phase 7

- Amazon CloudWatch.
- AWS Infrastructure Monitoring.
- Cloud Infrastructure Observability Foundations.
- EC2 Performance Monitoring.
- CPU Utilization Analysis.
- Application Load Balancer Monitoring.
- Application Request Monitoring.
- HTTP Response Code Analysis.
- Application Response Time Analysis.
- Infrastructure Metric Interpretation.
- Cloud Infrastructure Troubleshooting.
- Operational Performance Analysis.
- Capacity Planning Foundations.
- Metric-Driven Auto Scaling Design.
- AWS Cost Management.
- AWS Cost Anomaly Detection.
- Cloud Financial Management.
- FinOps Principles.
- Infrastructure Cost Analysis.
- Cloud Resource Optimization.
- Infrastructure Rightsizing Considerations.
- Amazon EBS Lifecycle Management.
- Cloud Resource Lifecycle Management.
- Infrastructure Cleanup Planning.
- Cloud Financial Governance.
- Operational Documentation.
- AWS Architecture Trade-Off Analysis.

---

## 🔄 From Infrastructure Deployment to Cloud Operations

The completion of Phase 7 represents the conclusion of the initial manual SecureTrack infrastructure implementation.

Throughout the project, I progressed through the complete cloud engineering workflow:

```text
          ARCHITECTURE DESIGN
                   |
                   v
          NETWORKING FOUNDATION
                   |
                   v
          INFRASTRUCTURE SECURITY
                   |
                   v
           DATABASE DEPLOYMENT
                   |
                   v
          APPLICATION DEPLOYMENT
                   |
                   v
              LOAD BALANCING
                   |
                   v
          INFRASTRUCTURE TROUBLESHOOTING
                   |
                   v
               AUTO SCALING
                   |
                   v
           OPERATIONAL MONITORING
                   |
                   v
          CLOUD FINANCIAL MANAGEMENT
                   |
                   v
          RESOURCE LIFECYCLE MANAGEMENT
                   |
                   v
          TECHNICAL DOCUMENTATION
```

This project demonstrates how individual AWS services can be integrated into a functional cloud application infrastructure.

More importantly, it demonstrates the engineering process required to move from architectural design to practical implementation, troubleshooting, scalability, monitoring, and financial analysis.

The next evolution of SecureTrack will focus on transforming the manually provisioned infrastructure into a reproducible and automated cloud environment.

The planned enhancements include Infrastructure as Code using Terraform, CI/CD automation using GitHub Actions, production-oriented application hardening, enhanced observability, and automated infrastructure lifecycle management.

The following sections summarize the major challenges encountered throughout the implementation, the solutions applied, the key technical achievements, and the future evolution of the SecureTrack project.

---
