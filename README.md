
# SecureTrack - End-to-End AWS 3-Tier Architecture (Multi-AZ)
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


# 🛠️ Challenges & Solutions — Engineering Decisions and Real-World Troubleshooting

## Overview

Throughout the development and deployment of SecureTrack, I encountered several technical, architectural, security, and operational challenges.

Building a functional AWS 3-tier architecture required more than simply following infrastructure provisioning procedures.

Each AWS service introduced specific configuration requirements, dependencies, and operational considerations that needed to be understood and addressed.

Rather than treating these challenges as implementation failures, I approached them as opportunities to strengthen my cloud engineering, infrastructure troubleshooting, and architectural decision-making skills.

This section documents the major challenges encountered throughout the project, the technical reasoning behind the selected solutions, the observed results, and the engineering lessons learned.

---

## Challenge 1 — Designing a Secure and Scalable Network Architecture

### 🔴 Problem

One of the initial challenges was designing a network architecture capable of supporting public application access while protecting backend application servers and sensitive database resources.

Deploying all infrastructure resources within a single public subnet would introduce unnecessary security risks, limited network isolation, and architectural dependencies.

The infrastructure also needed to support application distribution across multiple Availability Zones.

### 🔍 Technical Investigation

I identified three distinct infrastructure layers, each with different network connectivity and security requirements:

- Presentation Layer: Requires public application access.
- Application Layer: Requires controlled inbound and outbound connectivity.
- Database Layer: Requires restricted internal communication.

I also needed to ensure that the network design could accommodate additional application instances without requiring a complete infrastructure redesign.

### 🟢 Solution

I designed and implemented a dedicated Virtual Private Cloud using the CIDR block:

`10.0.0.0/16`

The VPC was segmented into six subnets distributed across two Availability Zones.

| Infrastructure Layer | us-east-1a | us-east-1b |
| --- | --- | --- |
| Public Layer | 10.0.1.0/24 | 10.0.2.0/24 |
| Application Layer | 10.0.11.0/24 | 10.0.12.0/24 |
| Database Layer | 10.0.21.0/24 | 10.0.22.0/24 |

I also implemented dedicated route tables for each infrastructure layer.

This allowed me to define different routing requirements according to the responsibilities of each subnet category.

### 📸 Supporting Evidence

![SecureTrack Multi-AZ Subnet Configuration](./screenshots/phase1-networking/subnets-configuration.png)

[View the Route Table Configuration](./screenshots/phase1-networking/route-tables.png)

### ✅ Result

- Successfully established a segmented 3-tier network architecture.
- Distributed infrastructure across two Availability Zones.
- Separated public-facing resources from backend resources.
- Established dedicated network boundaries for the database layer.
- Prepared the network architecture for horizontal application scaling.

### 🧠 Lesson Learned

Network architecture should be designed around infrastructure responsibilities, security requirements, and availability objectives before individual AWS resources are provisioned.

---

## Challenge 2 — Providing Internet Connectivity Without Exposing Private Instances

### 🔴 Problem

The private EC2 application servers required outbound Internet connectivity to download software packages, install Python dependencies, and communicate with required AWS services.

However, assigning public IP addresses to the application instances would compromise the intended network isolation.

The challenge was to provide outbound connectivity without introducing direct inbound Internet exposure.

### 🔍 Technical Investigation

I evaluated the different connectivity requirements of the public, application, and database layers.

The application instances required access to external software repositories and AWS service endpoints.

The database layer did not require a direct Internet route.

### 🟢 Solution

I implemented a NAT Gateway within the public infrastructure layer and configured the private application route table to forward outbound Internet traffic through it.

The database route table retained only the local VPC route.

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
             Internet
```

This configuration allowed private application instances to initiate authorized outbound connections without requiring publicly accessible IP addresses.

### 📸 Supporting Evidence

![Private Application Route Table with NAT Gateway Connectivity](./screenshots/phase1-networking/private-app-route-table.png)

[View the Isolated Database Route Table](./screenshots/phase1-networking/private-db-route-table.png)

### ✅ Result

- Successfully established outbound connectivity for private application resources.
- Successfully downloaded application dependencies.
- Maintained private EC2 network placement.
- Preserved network isolation for the database subnets.
- Reduced direct public infrastructure exposure.

### ⚖️ Architectural Trade-Off

To reduce the initial infrastructure cost, I implemented a single NAT Gateway.

Although this configuration was suitable for the demonstration environment, it introduced a shared outbound connectivity dependency across the two application Availability Zones.

A future production-oriented implementation could evaluate:

- Dedicated NAT Gateways per Availability Zone.
- VPC Interface Endpoints for supported AWS services.
- VPC Gateway Endpoints for supported services such as Amazon S3.
- Alternative outbound connectivity strategies based on workload requirements.

### 🧠 Lesson Learned

Cost optimization and infrastructure resilience must be evaluated together. Reducing the number of resources can lower expenditure while introducing additional architectural dependencies.

---

## Challenge 3 — Secure Administration of Private EC2 Instances Without SSH

### 🔴 Problem

The SecureTrack application instance was deployed inside a private subnet without a public IPv4 address.

This configuration prevented conventional direct SSH access from the Internet.

I still needed an administrative mechanism to configure the server, install dependencies, deploy the application, and troubleshoot infrastructure problems.

Introducing a publicly accessible SSH port would increase the administrative attack surface.

### 🔍 Technical Investigation

I considered the administrative access requirements of the private application server.

The traditional alternatives included:

- Assigning a public IPv4 address.
- Creating a bastion host.
- Establishing private VPN connectivity.
- Using AWS Systems Manager Session Manager.

The objective was to preserve the private network architecture while minimizing additional infrastructure requirements.

### 🟢 Solution

I implemented AWS Systems Manager Session Manager using a dedicated EC2 IAM role.

The role was named:

`securetrack-ec2-role`

The AWS-managed policy associated with the role was:

`AmazonSSMManagedInstanceCore`

After associating the IAM role with the EC2 instance and establishing the required service connectivity, I successfully opened an interactive Session Manager session.

```text
Authorized Administrator
            |
            v
        AWS IAM
            |
            v
AWS Systems Manager Session Manager
            |
            v
     Private EC2 Instance
```

### 📸 Supporting Evidence

![Dedicated EC2 IAM Role](./screenshots/phase2-security/iam-role-ec2.png)

![Successful Session Manager Connection](./screenshots/phase4-compute/ssm-session-manager.png)

### ✅ Result

- Successfully established remote administrative access.
- No public IPv4 address required.
- No inbound SSH port required.
- No dedicated bastion host required.
- Established an IAM-authorized administrative access mechanism.
- Preserved the intended private application infrastructure.

### 🧠 Lesson Learned

Cloud infrastructure administration does not need to depend on traditional publicly accessible management ports.

Identity-based access mechanisms can simplify infrastructure administration while reducing unnecessary network exposure.

---

## Challenge 4 — Restricting Communication Between Infrastructure Layers

### 🔴 Problem

The SecureTrack infrastructure required communication between multiple AWS resources.

However, allowing unrestricted network communication between infrastructure layers would undermine the security objectives of the architecture.

The challenge was to ensure that each layer could communicate with the appropriate resources while restricting unnecessary inbound access.

### 🔍 Technical Investigation

I identified the required communication paths:

- Internet users to the Application Load Balancer.
- Application Load Balancer to EC2 application instances.
- EC2 application instances to PostgreSQL.
- Administrative access through AWS Systems Manager.

Each infrastructure component required different network permissions.

### 🟢 Solution

I implemented three dedicated Security Groups.

| Security Group | Responsibility |
| --- | --- |
| securetrack-alb-sg | Control public application entry traffic |
| securetrack-app-sg | Restrict application traffic to authorized ALB resources |
| securetrack-db-sg | Restrict PostgreSQL access to authorized application resources |

The intended working application traffic model was:

| Source | Destination | Required Port |
| --- | --- | --- |
| Internet | Application Load Balancer | TCP 80 |
| Application Load Balancer | EC2 Application Instances | TCP 5000 |
| EC2 Application Instances | Amazon RDS PostgreSQL | TCP 5432 |

I used Security Group references to establish communication boundaries between the infrastructure layers.

This approach avoids maintaining individual application instance IP addresses in database inbound rules.

It also supports the introduction of additional application instances through Auto Scaling.

### 📸 Supporting Evidence

![Application Load Balancer Security Group](./screenshots/phase2-security/alb-security-group.png)

![Initial Application Security Group Configuration](./screenshots/phase2-security/app-security-group.png)

![Restricted PostgreSQL Security Group](./screenshots/phase2-security/db-security-group.png)

### ✅ Result

- Established dedicated security boundaries for each infrastructure layer.
- Restricted database inbound access to the application Security Group.
- Avoided direct public application server exposure.
- Established the network access model required for scalable application provisioning.

The initial application Security Group screenshot shows TCP port 80. The subsequent Flask and Target Group configuration introduced a requirement for TCP port 5000, which became an important troubleshooting consideration during Load Balancer integration.

### 🧠 Lesson Learned

Network security must be aligned with actual application behavior.

A logically correct security architecture can still prevent application functionality when communication ports and service configurations are inconsistent.

---

## Challenge 5 — Establishing Secure Connectivity Between EC2 and Amazon RDS

### 🔴 Problem

The SecureTrack application required persistent relational database storage.

Deploying Amazon RDS independently from the application server introduced several infrastructure dependencies.

A running EC2 instance and an available RDS database do not automatically guarantee successful database connectivity.

### 🔍 Technical Investigation

The database communication path required validation of several components:

- VPC routing.
- Private subnet placement.
- Application Security Group configuration.
- Database Security Group configuration.
- PostgreSQL endpoint accessibility.
- Database authentication.
- PostgreSQL client configuration.
- Application database connection settings.

### 🟢 Solution

I deployed Amazon RDS PostgreSQL using a dedicated database subnet group designed around the private database subnets.

The database Security Group was configured to accept PostgreSQL traffic on TCP port 5432 from the application Security Group.

Using AWS Systems Manager, I accessed the private EC2 application instance and established a PostgreSQL client connection to the RDS endpoint.

After successfully authenticating, I created the SecureTrack application database.

```sql
CREATE DATABASE securetrack;
```

I subsequently configured the application's database connection using an environment variable.

### 📸 Supporting Evidence

![Successful PostgreSQL Connection and Database Creation](./screenshots/phase4-compute/app-connected-rds.png)

[View the RDS Instance Configuration](./screenshots/phase3-database/rds-instance.png)

### ✅ Result

- Successfully established EC2-to-RDS connectivity.
- Successfully authenticated against PostgreSQL.
- Successfully created the `securetrack` database.
- Established an encrypted PostgreSQL client connection using TLS 1.2.
- Configured the application database connection.
- Established the foundation for centralized persistent application storage.

The PostgreSQL terminal session directly confirms database connectivity and database creation.

Complete application-level persistence and consistency across multiple application instances require separate validation.

### 🧠 Lesson Learned

Database integration requires end-to-end validation across networking, security, authentication, encryption, and application configuration.

Successful infrastructure provisioning is only the first step.

---

## Challenge 6 — Managing Sensitive Application Credentials

### 🔴 Problem

The SecureTrack application required database authentication credentials.

Embedding database passwords directly within application source code or publicly accessible GitHub repositories would introduce significant security risks.

Credential management also becomes increasingly important when reusable machine images and multiple application instances are introduced.

### 🔍 Technical Investigation

I identified several sensitive configuration risks:

- Hardcoded database passwords.
- Credentials stored in source code.
- Sensitive environment files.
- Credentials retained in shell history.
- Sensitive information embedded in reusable AMIs.
- Credentials exposed through technical documentation.

The objective was to separate sensitive information from publicly maintained application code.

### 🟢 Solution

I created a dedicated AWS Secrets Manager secret named:

`securetrack-db-credentials`

This established a centralized service for storing the database credentials.

The application deployment also demonstrated environment-based database connection configuration rather than requiring the connection string to be embedded directly in application source code.

### 📸 Supporting Evidence

![SecureTrack Database Credential Storage in AWS Secrets Manager](./screenshots/phase2-security/secrets-manager.png)

### ✅ Result

- Successfully created centralized database credential storage.
- Established the foundation for separating credentials from application source code.
- Identified secure runtime credential delivery requirements.
- Prepared the architecture for future IAM-authorized secret retrieval.

### ⚠️ Production Hardening Considerations

Creating a secret does not automatically establish secure runtime secret retrieval.

A complete Secrets Manager integration should include:

- Explicit least-privilege IAM permissions.
- Authorized `secretsmanager:GetSecretValue` access.
- Secure application-side secret retrieval.
- Runtime configuration management.
- Appropriate credential rotation.
- Protection against credential exposure through logs and shell history.
- Verification that sensitive credentials are not retained in reusable AMIs.

These requirements represent the next stage of credential management hardening.

### 🧠 Lesson Learned

Secrets management must cover the complete credential lifecycle, including storage, authorization, retrieval, usage, rotation, and eventual removal.

---

## Challenge 7 — Application Load Balancer Health Check Failures

### 🔴 Problem

This was one of the most significant technical troubleshooting challenges encountered during the SecureTrack deployment.

After successfully creating the Application Load Balancer and associating it with the application Target Group, I observed that the registered EC2 application instance was classified as:

`Unhealthy`

The AWS Management Console reported:

`Health checks failed`

Although the EC2 instance was running and the Load Balancer was active, the application target was not satisfying the health check requirements.

### 📸 Initial Failure Evidence

![Initial Unhealthy Application Target](./screenshots/phase5-load-balancing/target-unhealthy-overview.png)

![Application Target Health Check Failure Details](./screenshots/phase5-load-balancing/target-health-check-failed.png)

### 🔍 Technical Investigation

Rather than immediately deleting and recreating the infrastructure, I investigated the application communication path.

```text
Application Load Balancer
             |
             v
       Target Group
             |
             v
      Security Groups
             |
             v
       EC2 Instance
             |
             v
     Flask Application
             |
             v
       HTTP Response
```

The investigation focused on:

1. EC2 instance availability.
2. Flask application process availability.
3. Application network binding.
4. Application listening port.
5. Target Group port configuration.
6. Security Group communication rules.
7. Health check endpoint accessibility.
8. Application HTTP responses.

An important configuration discrepancy was identified between the initial Application Security Group and the actual Flask application configuration.

| Infrastructure Component | Observed Configuration |
| --- | --- |
| Public ALB Listener | TCP 80 |
| Initial Application Security Group | TCP 80 |
| Flask Application Listening Port | TCP 5000 |
| Target Group Port | TCP 5000 |
| Required Backend Communication | TCP 5000 |

The initial network rule therefore needed to be considered alongside the application process and Target Group configuration.

The available evidence identifies this discrepancy as a significant troubleshooting factor, although it does not establish it as the sole cause of the initial failure.

### 🟢 Solution

I used AWS Systems Manager Session Manager to access the private EC2 instance and validate the application runtime.

The application was running on:

`0.0.0.0:5000`

Successful HTTP communication was subsequently observed in the Flask application logs.

The application returned:

`HTTP 200 OK`

The logs also showed incoming requests from private IP addresses corresponding to the two public subnet ranges.

The successful responses demonstrated that the application communication path had been restored.

### 📸 Successful Application Responses

![Flask Application Returning Successful HTTP 200 Responses](./screenshots/phase5-load-balancing/flask-running-health-checks.png)

### 📸 Final Target Health Validation

![Application Target Successfully Recovered to Healthy Status](./screenshots/phase5-load-balancing/target-healthy.png)

### ✅ Result

| Validation Indicator | Before Troubleshooting | After Troubleshooting |
| --- | --- | --- |
| Registered Targets | 1 | 1 |
| Healthy Targets | 0 | 1 |
| Unhealthy Targets | 1 | 0 |
| Healthy Target Ratio | 0% | 100% |
| Application Delivery | Initial Health Check Failure | Functional |

After resolving the communication issue, I successfully accessed the SecureTrack application through the Application Load Balancer.

![SecureTrack Successfully Accessible Through the Application Load Balancer](./screenshots/phase5-load-balancing/app-running-alb.png)

This confirmed the successful restoration of the application delivery path.

### 🧠 Lesson Learned

A running virtual machine does not necessarily indicate a healthy application.

Infrastructure troubleshooting must follow the complete request path, including network routing, Security Groups, application processes, listening ports, and application responses.

This experience strengthened my ability to investigate cloud infrastructure incidents systematically rather than relying on trial-and-error configuration changes.

---

## Challenge 8 — Eliminating Dependency on a Single Application Server

### 🔴 Problem

Following the successful Load Balancer integration, SecureTrack was accessible to external users.

However, the application still depended on a single EC2 instance.

If that application instance became unavailable, the Load Balancer would have no alternative healthy application target.

The architecture therefore required additional compute redundancy.

### 🔍 Technical Investigation

I identified several limitations of the initial deployment:

- A single point of failure at the application layer.
- Dependency on manually configured infrastructure.
- Limited application processing capacity.
- Repetitive server configuration requirements.
- Limited flexibility during instance replacement.

Manually provisioning additional application instances would address part of the redundancy problem but would introduce additional operational complexity.

### 🟢 Solution

I implemented a standardized compute provisioning architecture combining:

- A custom Amazon Machine Image.
- An EC2 Launch Template.
- An EC2 Auto Scaling Group.
- Multi-AZ application instance provisioning.
- Application Load Balancer integration.

The Auto Scaling Group was configured with the following capacity boundaries:

| Capacity Parameter | Configuration |
| --- | --- |
| Minimum Capacity | 2 Instances |
| Desired Capacity | 2 Instances |
| Maximum Capacity | 4 Instances |

The custom AMI provided a reusable application server environment.

The Launch Template standardized instance provisioning.

The Auto Scaling Group managed the desired application compute capacity.

### 📸 Supporting Evidence

![SecureTrack Custom Amazon Machine Image](./screenshots/phase6-auto-scaling/ami-created.png)

![Auto Scaling Group Capacity Configuration](./screenshots/phase6-auto-scaling/auto-scaling-group-created.png)

### ✅ Result

- Successfully established a reusable server provisioning model.
- Successfully introduced automated EC2 capacity provisioning.
- Distributed application instances across two Availability Zones.
- Established application-layer redundancy.
- Established the foundation for automated instance replacement.
- Established the capacity boundaries required for future horizontal scaling.

### 🧠 Lesson Learned

High availability requires more than deploying a Load Balancer.

Application infrastructure must also provide sufficient redundant compute capacity and consistent application provisioning.

---

## Challenge 9 — Validating Multiple Application Instances After Auto Scaling

### 🔴 Problem

Launching additional EC2 instances does not necessarily establish that those instances are capable of serving application requests.

A newly provisioned server can pass infrastructure status checks while its application process remains unavailable.

After introducing Auto Scaling, I needed to validate both infrastructure health and application-level availability.

### 🔍 Technical Investigation

I distinguished between two separate validation mechanisms:

| Validation Mechanism | Responsibility |
| --- | --- |
| EC2 Status Checks | Evaluate Underlying Instance Health |
| ALB Target Group Health Checks | Evaluate Application Endpoint Availability |

I also needed to distinguish the desired capacity of the Auto Scaling Group from the total number of application instances registered with the Target Group.

### 🟢 Solution

I inspected the EC2 instance states and their infrastructure status checks.

I then reviewed the application Target Group health status.

### 📸 Multi-AZ EC2 Instance Validation

![Running SecureTrack Application Instances Across Two Availability Zones](./screenshots/phase6-auto-scaling/asg-instances.png)

### 📸 Application Target Validation

![Three Healthy SecureTrack Application Targets](./screenshots/phase6-auto-scaling/asg-targets-healthy.png)

### ✅ Result

| Validation Indicator | Observed Result |
| --- | --- |
| Running Application Instances | 3 |
| Availability Zones | 2 |
| EC2 Status Checks | 3/3 Passed per Running Instance |
| Auto Scaling Desired Capacity | 2 |
| Registered Application Targets | 3 |
| Healthy Application Targets | 3 |
| Unhealthy Application Targets | 0 |
| Healthy Target Ratio at Validation | 100% |

The observed deployment is consistent with the original standalone application instance remaining available alongside two additional Auto Scaling instances.

All three registered application targets successfully satisfied the configured health check requirements.

The result demonstrates a functional multi-instance application delivery environment.

It does not represent a measured availability SLA or a completed Availability Zone failure test.

### 🧠 Lesson Learned

Infrastructure health and application health must be validated independently.

Automated provisioning becomes operationally valuable when newly introduced resources are also capable of satisfying application delivery requirements.

---

## Challenge 10 — Maintaining Consistent Application Data Across Multiple Instances

### 🔴 Problem

Introducing multiple application instances creates an important data consistency challenge.

If every application server maintains its own local SQLite database, users may receive different incident records depending on which instance processes their request.

This can undermine the effectiveness of horizontal application scaling.

### 🔍 Technical Investigation

During the implementation, I validated two important but distinct milestones:

- Successful deployment and rendering of the SecureTrack dashboard.
- Successful authenticated PostgreSQL connectivity from the EC2 environment.

The application dashboard screenshot displays a local SQLite mode indicator.

The PostgreSQL terminal screenshot separately confirms successful remote database connectivity and creation of the `securetrack` database.

These observations highlighted the importance of distinguishing application availability from shared application data consistency.

### 🟢 Solution and Architectural Approach

I introduced Amazon RDS PostgreSQL as the intended centralized persistent data layer.

The target architecture is designed around multiple application instances communicating with the same managed PostgreSQL database.

```text
           Application Load Balancer
                      |
          +-----------+-----------+
          |                       |
          v                       v
    EC2 Instance A          EC2 Instance B
          |                       |
          +-----------+-----------+
                      |
                      v
              Shared PostgreSQL
                 Amazon RDS
                      |
                      v
            Centralized Incident Data
```

### ✅ Result

- Successfully established the managed PostgreSQL infrastructure.
- Successfully validated remote database connectivity.
- Successfully created the application database.
- Identified the shared-state requirements of horizontal scaling.
- Established the architectural foundation for centralized application persistence.

### 🔄 Further Validation

Complete shared application state validation should include:

- Creating an incident through one application instance.
- Retrieving the same incident through another instance.
- Verifying persistence after application instance replacement.
- Confirming that every application instance uses the intended PostgreSQL backend.
- Preventing unintended fallback to independent local SQLite databases.

### 🧠 Lesson Learned

Horizontal scaling is not simply about adding more servers.

Application instances must also follow a consistent data persistence and state management strategy.

---

## Challenge 11 — Establishing Operational Visibility After Deployment

### 🔴 Problem

After successfully deploying the application infrastructure, I needed to understand how the resources were behaving over time.

Resource status indicators provided useful deployment validation but did not provide sufficient visibility into application demand, compute consumption, or response behavior.

### 🔍 Technical Investigation

I identified several important operational questions:

- How much CPU capacity is the application consuming?
- Is the Load Balancer receiving application requests?
- Are application targets generating successful HTTP responses?
- Can backend response behavior be observed?
- Is additional compute capacity required?

### 🟢 Solution

I explored Amazon CloudWatch metrics for Amazon EC2 and the Application Load Balancer.

The selected metrics were:

| AWS Resource | Metric |
| --- | --- |
| Amazon EC2 | CPUUtilization |
| Application Load Balancer | RequestCount |
| Application Load Balancer | TargetResponseTime |
| Application Load Balancer | HTTPCode_Target_2XX_Count |

These metrics provided complementary perspectives on infrastructure utilization and application delivery behavior.

### 📸 EC2 Performance Monitoring

![EC2 CPU Utilization Monitoring](./screenshots/phase7-monitoring/cloudwatch-cpu.png)

### 📸 Application Load Balancer Monitoring

![Application Request and Response Monitoring](./screenshots/phase7-monitoring/cloudwatch-alb.png)

### ✅ Result

- Successfully observed EC2 CPU utilization.
- Recorded an approximate visible CPU peak of 1.79% during the demonstration window.
- Observed application request activity.
- Observed successful HTTP 2xx responses.
- Established visibility into target response time metrics.
- Identified opportunities for future monitoring and capacity planning.

These observations establish an operational monitoring baseline rather than a comprehensive production performance benchmark.

### 🧠 Lesson Learned

Effective infrastructure operations require continuous visibility into both resource utilization and application behavior.

Monitoring should provide evidence that supports troubleshooting, capacity planning, and architectural improvement.

---

## Challenge 12 — Identifying Unexpected AWS Infrastructure Costs

### 🔴 Problem

During the implementation, I identified that AWS infrastructure could continue generating expenditure independently of active application usage.

Initially, compute instances appeared to be the most obvious source of infrastructure costs.

However, cloud expenditure also includes storage, networking, managed database services, and supporting resources.

### 🔍 Technical Investigation

I explored AWS Cost Anomaly Detection to understand unexpected expenditure associated with the AWS environment.

The original project cost analysis recorded:

| Financial Indicator | Recorded Result |
| --- | --- |
| Number of Reported Cost Anomalies | 4 |
| Total Reported Anomaly Impact | $2.94 |
| Reported Total Spend | $3.30 |

The service-level breakdown identified Amazon EBS as the largest contributor.

### Cost Anomaly Breakdown

| AWS Service | Reported Impact |
| --- | ---: |
| Amazon EBS | $2.48 |
| Amazon VPC | $0.27 |
| Amazon RDS | $0.17 |
| AWS Secrets Manager | $0.02 |
| **Total** | **$2.94** |

Amazon EBS represented approximately 84.4% of the reported anomaly impact.

These figures were recorded during the original project analysis and do not represent a projected monthly operating cost for the complete architecture.

### 🟢 Solution

I reviewed the infrastructure lifecycle and identified resources that could remain billable even when application activity was limited or application instances were no longer required.

The review focused on:

- Unattached EBS volumes.
- Retained EBS snapshots.
- Custom AMIs and associated snapshots.
- NAT Gateways.
- Public IPv4 addresses.
- Application Load Balancers.
- Amazon RDS instances and backups.
- AWS Secrets Manager resources.

I established a resource cleanup and cost optimization strategy based on the complete infrastructure lifecycle.

### ✅ Result

- Identified unexpected infrastructure expenditure.
- Identified Amazon EBS as the largest reported anomaly contributor.
- Improved understanding of persistent AWS resource costs.
- Established resource cleanup priorities.
- Identified infrastructure rightsizing opportunities.
- Established a foundation for future AWS Budgets and cost allocation strategies.

The recorded financial information demonstrates cost analysis and financial awareness. It does not establish a verified amount of subsequent cost savings.

### 🧠 Lesson Learned

Cloud cost management is an engineering responsibility.

Infrastructure lifecycle decisions must account for every provisioned resource, not only the resources actively processing application requests.

---

## Challenge 13 — Avoiding Unintended Resource Recreation During Cleanup

### 🔴 Problem

Introducing EC2 Auto Scaling created an additional resource lifecycle consideration.

Manually terminating an EC2 instance managed by an Auto Scaling Group does not necessarily reduce infrastructure capacity.

If the desired capacity remains unchanged, Auto Scaling can provision a replacement instance.

This behavior can unintentionally maintain cloud expenditure when an environment is no longer required.

### 🟢 Solution and Operational Strategy

I identified the need to manage infrastructure cleanup according to resource dependencies rather than deleting resources individually without considering their relationships.

The cleanup strategy included:

1. Preserve required application data and documentation.
2. Review backup and snapshot requirements.
3. Reduce or remove Auto Scaling capacity.
4. Remove unnecessary application instances.
5. Remove unnecessary Load Balancer resources.
6. Review database infrastructure and retained backups.
7. Review custom AMIs and associated snapshots.
8. Remove unnecessary storage and network resources.
9. Verify subsequent AWS expenditure.

### Expected Cleanup Workflow

```text
Auto Scaling Group Configuration
                |
                v
Reduce or Remove Desired Capacity
                |
                v
Prevent Unwanted Instance Replacement
                |
                v
Remove Unnecessary Compute Resources
                |
                v
Review Supporting Infrastructure
                |
                v
Verify Remaining Billable Resources
```

### ✅ Result

- Identified the relationship between automated capacity management and infrastructure cleanup.
- Established a dependency-aware cleanup strategy.
- Reduced the risk of unintended resource recreation through improved lifecycle planning.
- Identified resources requiring independent cost verification.

The cleanup strategy was established during the project. Complete resource deletion and subsequent billing outcomes are not independently documented.

### 🧠 Lesson Learned

Infrastructure automation must be understood across the entire resource lifecycle.

The same mechanisms that improve application availability can also recreate infrastructure when cleanup operations are performed incorrectly.

---

## Challenge 14 — Transitioning From a Functional Demonstration to Production Readiness

### 🔴 Problem

By the end of the SecureTrack implementation, the application infrastructure had successfully demonstrated networking, security, application deployment, Load Balancing, Auto Scaling, monitoring, and financial analysis.

However, a functional cloud demonstration is not automatically equivalent to a fully hardened production environment.

Several operational requirements still needed to be considered before introducing real production workloads.

### 🔍 Technical Investigation

I identified several areas requiring additional production-oriented validation and improvement.

| Area | Initial Implementation | Production-Oriented Requirement |
| --- | --- | --- |
| Public Application Access | HTTP | HTTPS with ACM and HTTP Redirection |
| Application Runtime | Flask Development Server | Gunicorn or Equivalent Production WSGI Server |
| Application Debugging | Development Debug Mode Observed | Debug Mode Disabled |
| Application Process Management | Functional Execution | Managed Service and Automatic Restart |
| Credential Management | Secrets Manager Created | Verified IAM-Authorized Runtime Retrieval |
| Application Data | PostgreSQL Connectivity Validated | Shared PostgreSQL Persistence Across All Targets |
| Compute Availability | Multi-AZ EC2 Deployment | Controlled Instance Failure Testing |
| Database Availability | Multi-AZ Subnet Architecture | Verify RDS Multi-AZ Deployment and Failover |
| Dynamic Scaling | ASG Capacity Configured | Metric-Based Scaling Policies and Load Testing |
| Monitoring | CloudWatch Metrics | Alarms, Dashboards and Centralized Logging |
| Financial Management | Cost Anomaly Analysis | Budgets, Cost Allocation and Automated Lifecycle Controls |
| Infrastructure Provisioning | Manual AWS Console | Terraform Infrastructure as Code |
| Deployment Process | Manual Application Deployment | Automated CI/CD Pipeline |

### 🟢 Proposed Solution

The next evolution of SecureTrack will focus on transforming the manually deployed architecture into a reproducible, automated, and production-oriented infrastructure.

The proposed implementation includes:

- Terraform-based infrastructure provisioning.
- GitHub Actions CI/CD automation.
- Production-grade application process management.
- HTTPS integration using AWS Certificate Manager.
- Secure runtime secret retrieval.
- Centralized application data persistence.
- Enhanced CloudWatch monitoring and alerting.
- Automated infrastructure validation.
- Application load testing.
- Controlled infrastructure resilience testing.
- Automated resource lifecycle management.

### ✅ Result

The initial implementation established the technical foundation required for these enhancements.

The remaining improvements provide a structured roadmap for evolving SecureTrack from a functional AWS infrastructure project into a more mature DevOps engineering environment.

### 🧠 Lesson Learned

Professional cloud engineering requires understanding the difference between a functional deployment, a resilient architecture, and a fully validated production-ready system.

Recognizing these distinctions is essential for making responsible infrastructure engineering decisions.

---

# 📋 Challenges and Solutions — Summary

| Challenge | Engineering Solution or Approach | Result |
| --- | --- | --- |
| Network Segmentation | Multi-AZ VPC with Six Dedicated Subnets | Segmented Network Architecture |
| Private Internet Connectivity | NAT Gateway and Dedicated Route Tables | Outbound Connectivity Without Public EC2 IPs |
| Private Server Administration | IAM and AWS Systems Manager | Successful Remote Access Without Public SSH |
| Inter-Tier Network Security | Dedicated Security Groups | Controlled Infrastructure Communication |
| Database Connectivity | Private PostgreSQL Connection | Successful Authentication and Database Creation |
| Sensitive Credentials | AWS Secrets Manager | Centralized Credential Storage Established |
| ALB Health Check Failures | Structured Application and Network Troubleshooting | Target Recovered from Unhealthy to Healthy |
| Single Application Server | AMI, Launch Template and Auto Scaling | Multi-Instance Compute Architecture |
| Application Instance Validation | EC2 and ALB Health Checks | Three Healthy Targets and Zero Unhealthy Targets |
| Distributed Application Data | Centralized RDS Database Architecture | Database Connectivity Validated; Shared-State Validation Identified |
| Operational Visibility | Amazon CloudWatch | Compute and Application Delivery Metrics Observed |
| Unexpected AWS Expenditure | AWS Cost Anomaly Detection | Four Anomalies Analyzed |
| Resource Lifecycle Dependencies | Dependency-Aware Cleanup Strategy | Improved Infrastructure Lifecycle Planning |
| Production Readiness | Structured Infrastructure and DevOps Improvement Roadmap | Foundation Established for Future Automation and Hardening |

---

# 🧠 My Cloud Infrastructure Troubleshooting Methodology

Throughout SecureTrack, I progressively developed a structured approach to cloud infrastructure troubleshooting.

Rather than making random infrastructure changes, I focused on identifying the affected component, understanding its dependencies, collecting technical evidence, and validating the outcome after corrective actions.

```text
          PROBLEM IDENTIFICATION
                    |
                    v
           EVIDENCE COLLECTION
                    |
                    v
          DEPENDENCY INVESTIGATION
                    |
                    v
           ROOT CAUSE ANALYSIS
                    |
                    v
         CORRECTIVE ACTION SELECTION
                    |
                    v
           SOLUTION IMPLEMENTATION
                    |
                    v
          POST-RESOLUTION VALIDATION
                    |
                    v
          TECHNICAL DOCUMENTATION
                    |
                    v
           PREVENTIVE IMPROVEMENT
```

This methodology combines several cloud engineering disciplines:

- Network troubleshooting.
- Infrastructure security analysis.
- Linux systems administration.
- Application runtime investigation.
- Database connectivity validation.
- HTTP application troubleshooting.
- Infrastructure dependency analysis.
- Monitoring and performance analysis.
- Financial impact analysis.
- Infrastructure lifecycle management.

The SecureTrack project allowed me to apply these disciplines within a single integrated AWS environment.

---

# 🎓 Engineering Lessons and Professional Growth

One of the most valuable outcomes of SecureTrack was developing a deeper understanding of how cloud infrastructure components interact.

The project reinforced that cloud engineering is not simply about knowing individual AWS services.

It requires the ability to understand how networking, security, compute, databases, application delivery, scalability, monitoring, and cost management work together as a complete system.

Throughout this implementation, I strengthened my ability to:

- Translate architectural requirements into AWS infrastructure configurations.
- Design security boundaries according to application responsibilities.
- Investigate infrastructure and application connectivity failures.
- Diagnose configuration inconsistencies across multiple services.
- Implement reusable infrastructure provisioning mechanisms.
- Evaluate availability and scalability requirements.
- Interpret infrastructure and application monitoring metrics.
- Identify cloud expenditure and resource lifecycle risks.
- Document technical decisions and operational outcomes.
- Recognize production readiness requirements and architectural limitations.

The challenges encountered during SecureTrack were an essential part of the engineering experience.

Resolving infrastructure issues, validating successful configurations, and documenting the results provided practical experience that extends beyond theoretical AWS knowledge.

This project strengthened my understanding of the complete cloud infrastructure lifecycle and established a foundation for more advanced Infrastructure as Code, DevOps automation, and production cloud engineering projects.

---


# 🏆 Key Achievements & Project Results

## Project Achievement Overview

The successful implementation of SecureTrack represents a significant milestone in my practical AWS Cloud Architecture and DevOps Engineering journey.

Starting from an architectural concept, I progressively designed, deployed, secured, integrated, troubleshot, and monitored a functional AWS 3-tier application infrastructure.

The project allowed me to combine multiple cloud engineering disciplines within a single integrated environment, demonstrating how individual AWS services can work together to support a secure, resilient, and scalable application architecture.

Beyond infrastructure provisioning, SecureTrack demonstrates my ability to make architectural decisions, investigate technical problems, validate infrastructure behavior, evaluate operational costs, and identify opportunities for continuous improvement.

---

## 📊 Project Results at a Glance

| Key Performance Indicator | Achieved Result |
| --- | --- |
| AWS Region | US East — N. Virginia (us-east-1) |
| Architecture Model | 3-Tier Architecture |
| Implementation Phases | 8 — Phase 0 to Phase 7 |
| Availability Zones | 2 |
| Virtual Private Clouds | 1 |
| Dedicated Subnets | 6 |
| Public Subnets | 2 |
| Private Application Subnets | 2 |
| Private Database Subnets | 2 |
| Dedicated Route Tables | 3 |
| Internet Gateways | 1 |
| NAT Gateways | 1 |
| Dedicated Security Groups | 3 |
| EC2 IAM Roles | 1 |
| Centralized Database Secrets | 1 |
| Managed PostgreSQL Database | 1 |
| Custom Amazon Machine Images | 1 |
| EC2 Launch Templates | 1 |
| Application Load Balancers | 1 |
| Application Target Groups | 1 |
| EC2 Auto Scaling Groups | 1 |
| Minimum Auto Scaling Capacity | 2 Instances |
| Desired Auto Scaling Capacity | 2 Instances |
| Maximum Auto Scaling Capacity | 4 Instances |
| Running Application Instances Observed | 3 |
| Healthy Application Targets | 3 |
| Unhealthy Application Targets | 0 |
| Healthy Target Ratio at Final Validation | 100% |
| EC2 Infrastructure Status Checks | 3/3 Passed per Running Instance |
| Public Application Access | Successfully Validated |
| PostgreSQL Connectivity | Successfully Validated |
| Database Connection Encryption | TLS 1.2 Observed |
| CloudWatch Metrics Analyzed | 4 |
| Reported Cost Anomalies Analyzed | 4 |
| Reported Cost Anomaly Impact | $2.94 USD |
| Infrastructure Documentation Screenshots | 36 |

These results reflect the infrastructure configuration and operational observations recorded during the SecureTrack implementation.

The healthy target ratio represents the observed validation state rather than a long-term availability SLA.

---

## 1️⃣ Achievement — End-to-End AWS 3-Tier Architecture Implementation

One of the primary achievements of SecureTrack was successfully translating an architectural design into a functional AWS infrastructure environment.

I implemented three distinct infrastructure layers:

### Presentation Layer

- Internet-facing Application Load Balancer.
- Public subnets distributed across two Availability Zones.
- Centralized application entry point.
- HTTP listener configuration.
- Application traffic forwarding.
- Application health monitoring.

### Application Layer

- Private Amazon EC2 application instances.
- Python and Flask application execution.
- IAM role-based AWS service access.
- AWS Systems Manager administration.
- Custom Amazon Machine Image.
- Standardized EC2 Launch Template.
- EC2 Auto Scaling Group.

### Database Layer

- Amazon RDS PostgreSQL.
- Dedicated private database subnets.
- Restricted PostgreSQL network access.
- Centralized database credential storage.
- Successfully validated encrypted PostgreSQL connectivity.

The implementation demonstrates how networking, security, application processing, and managed database services can be integrated within a structured AWS architecture.

[View the Global SecureTrack Architecture](./architecture-diagram.png)

---

## 2️⃣ Achievement — Multi-AZ Network Infrastructure

I successfully designed and implemented a dedicated AWS networking environment distributed across two Availability Zones.

The network architecture includes:

- One custom VPC using the `10.0.0.0/16` CIDR block.
- Six dedicated subnets.
- Three infrastructure layers.
- Three dedicated route tables.
- One Internet Gateway.
- One NAT Gateway.
- Controlled Internet connectivity for private application resources.
- Isolated database network routing.

### Network Distribution

| Infrastructure Layer | Availability Zone A | Availability Zone B |
| --- | --- | --- |
| Presentation | 10.0.1.0/24 | 10.0.2.0/24 |
| Application | 10.0.11.0/24 | 10.0.12.0/24 |
| Database | 10.0.21.0/24 | 10.0.22.0/24 |

This implementation established the networking foundation required for application security, compute redundancy, and horizontal scalability.

### Engineering Value

- Network segmentation.
- Controlled traffic routing.
- Separation of infrastructure responsibilities.
- Reduced direct public exposure.
- Multi-AZ infrastructure design.
- Preparation for resilient application deployment.

[View the Networking Implementation](./screenshots/phase1-networking/)

---

## 3️⃣ Achievement — Defense-in-Depth Cloud Security Architecture

Security was integrated throughout the SecureTrack infrastructure rather than being introduced exclusively after application deployment.

I implemented multiple complementary security controls covering network access, administrative access, identity management, instance metadata protection, and database credential storage.

### Security Controls Implemented

| Security Area | Implementation |
| --- | --- |
| Network Isolation | Public and Private Subnet Segmentation |
| Network Access Control | Dedicated AWS Security Groups |
| Inter-Tier Communication | Security Group References |
| Application Server Exposure | Private EC2 Instances |
| Administrative Access | AWS Systems Manager Session Manager |
| Identity Management | Dedicated EC2 IAM Role |
| Instance Metadata Protection | IMDSv2 Required on Initial EC2 Instance |
| Database Credential Storage | AWS Secrets Manager |
| Database Access | Restricted PostgreSQL Security Group |
| Database Transport Encryption | TLS 1.2 Validated Through PostgreSQL Client |

These controls demonstrate the application of defense-in-depth principles across multiple infrastructure layers.

The architecture establishes a foundation for further security hardening, including HTTPS, runtime secret retrieval, credential rotation, and automated security validation.

[View the Security Implementation](./screenshots/phase2-security/)

---

## 4️⃣ Achievement — Secure Remote Infrastructure Administration

One of the important operational achievements was successfully administering a private EC2 instance without assigning a public IPv4 address or exposing an inbound SSH port.

Using AWS Systems Manager Session Manager, I established interactive administrative access to the application server.

This allowed me to perform:

- Linux server administration.
- Application environment configuration.
- Python dependency installation.
- Application deployment.
- PostgreSQL connectivity testing.
- Application troubleshooting.
- Infrastructure validation.

### Administrative Access Results

| Validation Area | Result |
| --- | --- |
| Public EC2 IPv4 Address Required | No |
| Public SSH Port Required | No |
| Dedicated Bastion Host Required | No |
| IAM Role Association | Successful |
| Session Manager Connectivity | Successful |
| Interactive Shell Access | Successful |

This implementation demonstrates how identity-based administration can reduce unnecessary network exposure while maintaining operational access to private infrastructure.

[View the Session Manager Validation](./screenshots/phase4-compute/ssm-session-manager.png)

---

## 5️⃣ Achievement — Successful Python/Flask Application Deployment

SecureTrack was successfully deployed within the AWS private compute environment.

The application was designed as a cybersecurity incident tracking platform inspired by Security Operations Center workflows.

The implementation included:

- Python application runtime configuration.
- Flask application deployment.
- Python virtual environment usage.
- Application dependency installation.
- SQLAlchemy integration.
- PostgreSQL database driver installation.
- Environment-based application configuration.
- Application network binding.
- HTTP application execution.

### Application Functional Results

The SecureTrack dashboard successfully rendered four demonstration incident records covering different severity levels and investigation statuses.

| Incident Severity | Demonstrated Status |
| --- | --- |
| Critical | Investigating |
| High | Open |
| Medium | Resolved |
| Low | Closed |

The application interface also provides incident creation, viewing, editing, deletion, severity filtering, and status filtering controls.

![SecureTrack Incident Management Dashboard Running Behind AWS Application Load Balancer](./screenshots/phase5-load-balancing/app-running-alb.png)

The successful dashboard deployment demonstrates the integration of application development, Linux administration, networking, and AWS infrastructure engineering.

[View the SecureTrack Application Source Code](./app/)

---

## 6️⃣ Achievement — Managed PostgreSQL Database Integration

I successfully deployed Amazon RDS PostgreSQL and established connectivity from the private EC2 application environment.

The implementation included:

- A dedicated database subnet group.
- Private database network architecture.
- Restricted PostgreSQL network access.
- Database authentication.
- Encrypted PostgreSQL client communication.
- Creation of the SecureTrack application database.
- Environment-based database connection configuration.

### Database Validation Results

| Validation Area | Result |
| --- | --- |
| Database Engine | PostgreSQL |
| Database Instance | securetrack-rds-postgres |
| Application Database | securetrack |
| Database Communication Port | 5432 |
| EC2-to-RDS Connectivity | Successful |
| PostgreSQL Authentication | Successful |
| Database Creation | Successful |
| Observed Connection Encryption | TLS 1.2 |

The successful database connectivity test established the foundation for centralized persistent application storage.

Complete shared-data consistency across all application instances remains an additional validation requirement.

[View the PostgreSQL Connectivity Validation](./screenshots/phase4-compute/app-connected-rds.png)

---

## 7️⃣ Achievement — Successful Application Load Balancer Integration

I successfully implemented an internet-facing Application Load Balancer to provide centralized public access to the SecureTrack application.

The Load Balancer was deployed across two Availability Zones and configured to forward HTTP requests to private EC2 application targets.

### Application Delivery Configuration

| Infrastructure Component | Configuration |
| --- | --- |
| Load Balancer | securetrack-alb |
| Load Balancer Type | Application |
| Deployment Model | Internet-facing |
| Availability Zones | 2 |
| Public Listener | HTTP Port 80 |
| Target Group | securetrack-tg |
| Backend Application Port | 5000 |
| Application Server Placement | Private Subnets |
| Public Application Access | Successfully Validated |

The successful implementation demonstrates that application resources can remain within private infrastructure while being accessible through a controlled public entry point.

[View the Load Balancing Implementation](./screenshots/phase5-load-balancing/)

---

## 8️⃣ Achievement — Successful Infrastructure Troubleshooting and Incident Resolution

One of the most valuable technical achievements of SecureTrack was identifying and resolving the initial Application Load Balancer health check failure.

During the initial integration, the registered application target was classified as unhealthy despite the successful provisioning of the EC2 instance and Application Load Balancer.

I investigated the communication path between the Load Balancer and the application server, focusing on:

- Application process availability.
- Application network binding.
- Application listening ports.
- Security Group configuration.
- Target Group configuration.
- Application health check responses.

After troubleshooting the communication issue, the application successfully returned HTTP 200 responses and the registered target recovered to a healthy state.

### Application Health Recovery

| Implementation Stage | Registered Targets | Healthy | Unhealthy |
| --- | ---: | ---: | ---: |
| Initial ALB Integration | 1 | 0 | 1 |
| After Troubleshooting | 1 | 1 | 0 |
| After Auto Scaling Integration | 3 | 3 | 0 |

### Before Troubleshooting

![Initial SecureTrack Application Health Check Failure](./screenshots/phase5-load-balancing/target-unhealthy-overview.png)

### After Troubleshooting and Auto Scaling

![SecureTrack Final Validation with Three Healthy Application Targets](./screenshots/phase6-auto-scaling/asg-targets-healthy.png)

This progression demonstrates my ability to investigate infrastructure and application integration issues, restore functional application communication, and validate the results through technical evidence.

The exact isolated root cause was not independently captured, but the unsuccessful and successful application delivery states are documented.

---

## 9️⃣ Achievement — Standardized and Reusable Compute Infrastructure

Rather than manually configuring every application server, I transformed the initial EC2 environment into a reusable compute provisioning model.

This implementation combined:

- A custom Amazon Machine Image.
- A standardized EC2 Launch Template.
- A dedicated EC2 Auto Scaling Group.

### Infrastructure Standardization Workflow

```text
Manually Configured EC2 Instance
               |
               v
     Validated Application Environment
               |
               v
       Custom Amazon Machine Image
          securetrack-app-ami
               |
               v
          EC2 Launch Template
      securetrack-launch-template
               |
               v
         EC2 Auto Scaling Group
           securetrack-asg
               |
               v
     Repeatable EC2 Instance Provisioning
```

This approach demonstrates the transition from individually configured servers to standardized infrastructure provisioning.

It establishes a foundation for future immutable infrastructure, automated image creation, Terraform deployment, and CI/CD integration.

[View the Custom AMI](./screenshots/phase6-auto-scaling/ami-created.png)

[View the Launch Template Creation](./screenshots/phase6-auto-scaling/launch-template-created.png)

---

## 🔟 Achievement — Horizontal Scalability and Multi-AZ Compute Deployment

The implementation of EC2 Auto Scaling represents a major architectural achievement of SecureTrack.

I successfully configured an Auto Scaling Group using a standardized application image and Launch Template.

### Auto Scaling Capacity Configuration

| Capacity Parameter | Value |
| --- | --- |
| Minimum Capacity | 2 Instances |
| Desired Capacity | 2 Instances |
| Maximum Capacity | 4 Instances |
| Instance Type | t3.micro |
| Auto Scaling Group Status | At Desired Capacity |

The configured Auto Scaling Group supports an increase from two to four managed instances when an appropriate scaling action is applied.

This represents a potential 100% increase in managed instance count within the configured scaling boundaries.

### Observed Compute Deployment

| Validation Area | Observed Result |
| --- | --- |
| Running Application Instances | 3 |
| Availability Zones | 2 |
| Healthy Registered Targets | 3 |
| Unhealthy Registered Targets | 0 |
| EC2 Status Checks | 3/3 Passed per Running Instance |

![SecureTrack Multi-AZ EC2 Application Instances](./screenshots/phase6-auto-scaling/asg-instances.png)

The observed deployment is consistent with the initial standalone application instance remaining available alongside two additional Auto Scaling instances.

This implementation establishes the foundation for:

- Application-layer redundancy.
- Standardized instance replacement.
- Automated compute provisioning.
- Horizontal application scaling.
- Improved infrastructure maintainability.
- Reduced dependency on a single application server.

The configured capacity range demonstrates scalability readiness rather than a measured increase in application throughput.

[View the Auto Scaling Implementation](./screenshots/phase6-auto-scaling/)

---

## 1️⃣1️⃣ Achievement — Application Availability and Resilience Engineering

Throughout SecureTrack, I incorporated architectural decisions intended to improve application resilience.

These decisions included:

- Multi-AZ network architecture.
- Multi-AZ Application Load Balancer deployment.
- Multiple application instances.
- Application-level health checks.
- Standardized EC2 provisioning.
- Automated compute capacity management.
- Managed database infrastructure.
- Separation of application processing and persistent data storage.

### Availability Architecture Results

| Infrastructure Layer | Availability Strategy |
| --- | --- |
| Presentation Layer | Multi-AZ Application Load Balancer |
| Application Layer | Multiple EC2 Instances Across Two Availability Zones |
| Compute Lifecycle | EC2 Auto Scaling Group |
| Application Health | ALB Target Group Health Checks |
| Database Layer | Dedicated Multi-AZ DB Subnet Group |
| Infrastructure Recovery | Reusable AMI and Launch Template |

These architectural decisions reduce dependency on individual application servers and establish a foundation for fault-tolerant cloud infrastructure.

Full end-to-end high availability would additionally require verified RDS Multi-AZ deployment, consistent shared application state, resilient outbound network connectivity, and controlled failure testing.

---

## 1️⃣2️⃣ Achievement — Operational Monitoring and Observability

After successfully deploying the application infrastructure, I explored Amazon CloudWatch to establish visibility into compute and application delivery behavior.

### Metrics Analyzed

| AWS Resource | CloudWatch Metric |
| --- | --- |
| Amazon EC2 | CPUUtilization |
| Application Load Balancer | RequestCount |
| Application Load Balancer | TargetResponseTime |
| Application Load Balancer | HTTPCode_Target_2XX_Count |

The monitoring results provided visibility into:

- Compute resource utilization.
- Application request activity.
- Backend application response behavior.
- Successful HTTP responses.
- Operational performance trends.

The monitored EC2 instance recorded an approximate visible CPU utilization peak of 1.79% during the selected demonstration window.

![SecureTrack EC2 CPU Utilization](./screenshots/phase7-monitoring/cloudwatch-cpu.png)

![SecureTrack Application Load Balancer Monitoring](./screenshots/phase7-monitoring/cloudwatch-alb.png)

These observations demonstrate practical familiarity with AWS infrastructure monitoring and provide a foundation for future proactive alerting, centralized logging, automated monitoring dashboards, and metric-driven scaling.

The observed monitoring results are specific to the demonstration workload and do not represent production-scale performance benchmarks.

---

## 1️⃣3️⃣ Achievement — Cloud Financial Management and FinOps Awareness

SecureTrack also introduced practical cloud cost management experience.

Rather than focusing exclusively on infrastructure functionality, I analyzed AWS resource consumption and unexpected expenditure using AWS Cost Anomaly Detection.

### Recorded Financial Results

| Financial Indicator | Reported Result |
| --- | --- |
| Cost Anomalies Analyzed | 4 |
| Total Anomaly Impact | $2.94 USD |
| Reported Total Spend | $3.30 USD |
| Largest Anomaly Contributor | Amazon EBS |
| Amazon EBS Anomaly Impact | $2.48 USD |
| EBS Share of Total Anomaly Impact | Approximately 84.4% |

The financial analysis reinforced the importance of understanding the complete infrastructure lifecycle.

I identified several areas requiring financial consideration:

- EC2 instance running costs.
- EBS volume and snapshot retention.
- Custom AMI storage dependencies.
- NAT Gateway expenditure.
- Application Load Balancer expenditure.
- Amazon RDS instance costs.
- AWS Secrets Manager charges.
- Resource cleanup dependencies.

These observations demonstrate practical FinOps awareness and the importance of balancing availability, security, scalability, and infrastructure expenditure.

The reported figures reflect the original cost analysis rather than a verified monthly operating cost or measured cost savings.

---

## 1️⃣4️⃣ Achievement — Infrastructure Lifecycle Management

SecureTrack allowed me to explore the complete lifecycle of AWS infrastructure resources.

This includes more than resource creation.

Effective infrastructure engineering also requires understanding resource dependencies, maintenance requirements, replacement mechanisms, and decommissioning strategies.

### Infrastructure Lifecycle Considerations

- Resource provisioning.
- Infrastructure configuration.
- Application deployment.
- Infrastructure validation.
- Application troubleshooting.
- Capacity management.
- Resource monitoring.
- Financial analysis.
- Backup and retention considerations.
- Infrastructure cleanup planning.
- Technical documentation.

The project reinforced the importance of managing AWS resources as interconnected infrastructure components rather than isolated services.

This establishes a foundation for introducing Infrastructure as Code and automated lifecycle management in future project iterations.

---

## 1️⃣5️⃣ Achievement — Comprehensive Technical Documentation

An important part of SecureTrack was documenting the complete implementation process.

Rather than presenting only the final architecture, I documented the infrastructure deployment progressively across eight implementation phases.

The documentation includes:

- Global architecture design.
- Network architecture and subnet configurations.
- Security architecture and IAM configuration.
- Database deployment.
- Application deployment.
- Load Balancer configuration.
- Health check troubleshooting.
- Auto Scaling configuration.
- Operational monitoring.
- Financial analysis.
- Architectural trade-offs.
- Challenges and solutions.
- Future infrastructure improvements.

### Screenshot Documentation Coverage

| Implementation Phase | Screenshots |
| --- | ---: |
| Phase 1 — Networking | 8 |
| Phase 2 — Security | 5 |
| Phase 3 — Database | 2 |
| Phase 4 — Compute | 5 |
| Phase 5 — Load Balancing | 8 |
| Phase 6 — Auto Scaling | 6 |
| Phase 7 — Monitoring | 2 |
| **Total** | **36** |

The architecture diagram is maintained separately from the implementation screenshots.

This documentation provides a visual record of the infrastructure configuration, deployment milestones, troubleshooting process, and operational validation.

[Explore the Complete Implementation Screenshots](./screenshots/)

---

# 📈 SecureTrack - Infrastructure Evolution

The following comparison illustrates how the project evolved from its initial architectural concept into a functional multi-instance AWS application infrastructure.

| Engineering Area | Initial State | Final Validated State |
| --- | --- | --- |
| Architecture | Design Concept | Functional AWS Infrastructure |
| Networking | No Dedicated Environment | Multi-AZ VPC with Six Subnets |
| Security | Architectural Requirements | Dedicated Security Controls |
| Application Hosting | Local Application Environment | Private EC2 Application Deployment |
| Remote Administration | No Established Access Mechanism | AWS Systems Manager |
| Database Infrastructure | Local Development Database | Managed RDS PostgreSQL Provisioned and Reachable |
| Application Access | No Public AWS Entry Point | Internet-facing Application Load Balancer |
| Application Health | Initial Health Check Failure | Three Healthy Registered Targets |
| Compute Infrastructure | Single Manually Configured Instance | Multiple Standardized EC2 Instances |
| Scalability | Manual Server Provisioning | EC2 Auto Scaling Group |
| Availability | Single Application Server | Multi-AZ Application Compute |
| Monitoring | No Established Monitoring Baseline | CloudWatch Metric Analysis |
| Financial Visibility | Initial Cost Considerations | Cost Anomaly Analysis |
| Infrastructure Lifecycle | Manual Resource Creation | Dependency-Aware Lifecycle Strategy |
| Documentation | Architecture Diagram | Eight Documented Implementation Phases |

---

# 🎯 Project Objectives Achievement Matrix

The following matrix evaluates the original SecureTrack project objectives against the implementation results.

| Project Objective | Implementation Result | Status |
| --- | --- | --- |
| Design an AWS 3-Tier Architecture | Architecture Designed and Implemented | Achieved |
| Establish Multi-AZ Networking | Six Subnets Across Two Availability Zones | Achieved |
| Protect Backend Infrastructure | Private Subnets and Security Groups | Achieved |
| Establish Secure Administrative Access | AWS Systems Manager Session Manager | Achieved |
| Implement Identity-Based Access | Dedicated EC2 IAM Role | Achieved |
| Establish Centralized Credential Storage | AWS Secrets Manager Secret Created | Achieved |
| Deploy a Managed Database | Amazon RDS PostgreSQL | Achieved |
| Validate Database Connectivity | Successful Encrypted PostgreSQL Connection | Achieved |
| Deploy the Application | Functional Python/Flask Application | Achieved |
| Establish Public Application Delivery | Internet-facing Application Load Balancer | Achieved |
| Resolve Application Health Check Issues | Target Recovered to Healthy Status | Achieved |
| Standardize Application Servers | Custom AMI and Launch Template | Achieved |
| Implement Automated Compute Provisioning | EC2 Auto Scaling Group | Achieved |
| Establish Multi-AZ Compute Redundancy | Running Instances Across Two Availability Zones | Achieved |
| Validate Multiple Healthy Application Targets | Three Healthy Targets, Zero Unhealthy | Achieved |
| Establish Infrastructure Monitoring | Amazon CloudWatch Metrics | Achieved |
| Analyze Unexpected Cloud Expenditure | Cost Anomaly Detection Analysis | Achieved |
| Document the Complete Infrastructure | Eight Phases and 36 Screenshots | Achieved |
| Verify Shared PostgreSQL Persistence Across All Targets | Database Connectivity Validated; Cross-Instance Testing Required | Further Validation |
| Validate Complete Multi-AZ Database Failover | Database Subnet Architecture Established | Further Validation |
| Validate Demand-Based Dynamic Scaling | ASG Capacity Boundaries Established | Further Validation |
| Implement Production-Grade HTTPS | HTTP Application Delivery Validated | Planned |
| Automate Infrastructure Provisioning | Terraform Implementation Planned | Planned |
| Automate Application Deployment | GitHub Actions CI/CD Planned | Planned |

The matrix demonstrates the successful completion of the primary infrastructure implementation objectives while identifying additional opportunities for production hardening and automation.

---

# 🚀 Overall Engineering Achievement

SecureTrack demonstrates my ability to approach cloud infrastructure as a complete engineering system.

Throughout this project, I progressed from designing an architecture to implementing and validating a functional AWS application environment.

The project combined several engineering responsibilities:

- Cloud architecture design.
- Network infrastructure engineering.
- Infrastructure security.
- Linux systems administration.
- Python application deployment.
- Managed database integration.
- Application traffic management.
- Infrastructure troubleshooting.
- Automated compute provisioning.
- Application availability engineering.
- Operational monitoring.
- Cloud financial management.
- Technical documentation.

The most valuable achievement was not simply deploying individual AWS services.

It was successfully integrating those services into a functional infrastructure while understanding their dependencies, operational responsibilities, security requirements, scalability capabilities, and financial implications.

SecureTrack establishes a practical foundation for my continued evolution toward advanced Cloud Engineering, DevOps, DevSecOps, Infrastructure as Code, and Cloud Architecture projects.

---


# 🛠️ Technical Skills Demonstrated

## Technical Competency Overview

The SecureTrack project provided an opportunity to apply a comprehensive range of cloud computing, infrastructure engineering, security, application deployment, and operational management skills within a practical AWS environment.

Rather than working with isolated AWS services, I designed and implemented an integrated infrastructure in which networking, security, compute, databases, application delivery, scalability, monitoring, and financial management work together.

This hands-on implementation demonstrates my ability to approach cloud engineering from both architectural and operational perspectives.

The following sections summarize the technical competencies demonstrated throughout the project.

---

## 1️⃣ AWS Cloud Architecture & Solutions Design

The project demonstrates my ability to translate architectural requirements into a functional AWS infrastructure.

### Technical Competencies

- AWS Solutions Architecture.
- 3-Tier Application Architecture.
- Multi-AZ Infrastructure Design.
- Distributed Application Architecture.
- Infrastructure Component Selection.
- High Availability Architecture Design.
- Fault Tolerance Strategy.
- Horizontal Scalability Design.
- Infrastructure Dependency Analysis.
- Separation of Infrastructure Responsibilities.
- Cloud Architecture Trade-Off Analysis.
- Infrastructure Lifecycle Planning.
- Architecture Documentation.

### Practical Implementation

I designed and implemented a complete AWS infrastructure consisting of three distinct architectural layers:

- Presentation Layer.
- Application Layer.
- Database Layer.

The infrastructure was distributed across two Availability Zones and incorporated managed AWS services, private compute resources, controlled network communication, and automated compute provisioning.

### Supporting Evidence

[SecureTrack Global Architecture Diagram](./architecture-diagram.png)

---

## 2️⃣ Cloud Networking & Network Engineering

Cloud networking was one of the foundational components of SecureTrack.

I designed and configured a dedicated AWS network environment that supports public application access while maintaining private application and database infrastructure.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Amazon VPC | Dedicated Virtual Private Cloud |
| IPv4 CIDR | Network Address Planning |
| Public Subnets | Internet-Facing Infrastructure |
| Private Application Subnets | Protected EC2 Application Infrastructure |
| Private Database Subnets | Dedicated Database Network |
| Internet Gateway | Public Internet Connectivity |
| NAT Gateway | Outbound Connectivity for Private Instances |
| Route Tables | Layer-Specific Traffic Routing |
| Security Groups | Stateful Network Access Control |
| Availability Zones | Distributed Infrastructure Placement |
| DNS | Application Load Balancer Endpoint Access |

### Technical Competencies

- TCP/IP Networking.
- IPv4 Addressing.
- CIDR Calculation.
- Subnetting.
- Network Segmentation.
- Public and Private Network Design.
- AWS VPC Configuration.
- Route Table Management.
- Internet Gateway Configuration.
- NAT Gateway Configuration.
- Private Network Connectivity.
- Network Traffic Flow Analysis.
- TCP Port Configuration.
- Network Access Control.
- Security Group References.
- Application-to-Database Connectivity.
- Multi-AZ Network Architecture.
- Network Troubleshooting.

### Practical Implementation Results

- One dedicated VPC using `10.0.0.0/16`.
- Six dedicated subnets.
- Three dedicated route tables.
- Two Availability Zones.
- One Internet Gateway.
- One NAT Gateway.
- Three dedicated Security Groups.

[View Networking Implementation Evidence](./screenshots/phase1-networking/)

---

## 3️⃣ AWS Cloud Security & DevSecOps Foundations

Security was integrated throughout the infrastructure design and implementation process.

Rather than exposing all infrastructure components directly to the Internet, I implemented multiple complementary security controls covering network access, identity management, administrative access, instance metadata protection, and credential storage.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| AWS IAM | EC2 Role-Based Access |
| IAM Instance Profiles | EC2 Identity Integration |
| AWS Security Groups | Infrastructure Communication Controls |
| AWS Systems Manager | Secure Infrastructure Administration |
| Session Manager | Remote Access Without Public SSH |
| AWS Secrets Manager | Centralized Credential Storage |
| AWS KMS | AWS-Managed Secret Encryption |
| IMDSv2 | Enhanced EC2 Instance Metadata Protection |
| TLS | Encrypted PostgreSQL Client Communication |

### Technical Competencies

- Defense-in-Depth Architecture.
- Principle of Least Privilege.
- Cloud Identity and Access Management.
- IAM Role Configuration.
- IAM Policy Association.
- Temporary AWS Credential Concepts.
- Network Security Architecture.
- Security Group Configuration.
- Inter-Tier Communication Restrictions.
- Private Infrastructure Security.
- Secure Remote Administration.
- Instance Metadata Security.
- Secrets Management.
- Environment-Based Configuration.
- Credential Exposure Prevention.
- Encrypted Database Communication.
- Infrastructure Security Hardening.
- DevSecOps Architecture Foundations.
- Security Risk Identification.

### Practical Implementation Results

- Three dedicated Security Groups.
- One dedicated EC2 IAM role.
- AWS Systems Manager Session Manager integration.
- Private EC2 administration without public SSH access.
- IMDSv2 enforcement on the initial application instance.
- Centralized database credential storage.
- Restricted PostgreSQL network access.
- Successful TLS-encrypted PostgreSQL client communication.

[View Security Implementation Evidence](./screenshots/phase2-security/)

---

## 4️⃣ Linux Systems Administration

The deployment of SecureTrack required direct interaction with the Linux application server environment.

Using AWS Systems Manager Session Manager, I configured the private EC2 instance and prepared the operating system environment required to execute the application.

### Technical Competencies

- Linux Server Administration.
- Command-Line Interface Operations.
- Bash Shell Usage.
- Remote Server Administration.
- Linux Application Environment Configuration.
- Software Package Installation.
- Python Runtime Configuration.
- Python Virtual Environment Management.
- Application Dependency Management.
- Environment Variable Configuration.
- Application Process Execution.
- Application Log Interpretation.
- Network Connectivity Investigation.
- PostgreSQL Client Usage.
- Server Configuration Troubleshooting.

### Practical Implementation

The Linux environment was used to:

- Install the required application dependencies.
- Configure the Python application runtime.
- Deploy and execute the Flask application.
- Establish PostgreSQL connectivity.
- Investigate application availability.
- Validate successful HTTP responses.
- Prepare the reusable application server image.

### Supporting Evidence

[Secure Remote Linux Administration](./screenshots/phase4-compute/ssm-session-manager.png)

[Python Dependency Installation](./screenshots/phase4-compute/python-dependencies-installed.png)

[Flask Application Execution](./screenshots/phase4-compute/app-running-ec2.png)

---

## 5️⃣ Amazon EC2 & Cloud Compute Engineering

The SecureTrack compute layer was implemented using Amazon EC2.

The initial application instance was manually configured and subsequently used as the foundation for a reusable and scalable application server environment.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Amazon EC2 | Private Application Server Deployment |
| EC2 Instance Types | Compute Resource Selection |
| Amazon EBS | Instance Storage |
| Amazon Machine Image | Reusable Application Server Image |
| EC2 Launch Template | Standardized Instance Provisioning |
| EC2 Auto Scaling | Automated Capacity Management |
| EC2 Status Checks | Infrastructure Health Validation |
| Instance Metadata Service | Instance Metadata Configuration |

### Technical Competencies

- EC2 Instance Provisioning.
- Cloud Virtual Machine Administration.
- Compute Resource Selection.
- Private EC2 Deployment.
- Linux-Based Compute Infrastructure.
- IAM Role Association.
- Instance Metadata Configuration.
- EBS Storage Concepts.
- Custom AMI Creation.
- Machine Image Lifecycle Management.
- EC2 Launch Template Configuration.
- Standardized Server Provisioning.
- Multi-AZ Compute Deployment.
- Instance Health Validation.
- Compute Capacity Management.
- Compute Resource Lifecycle Management.
- Infrastructure Rightsizing Considerations.

### Practical Implementation Results

- Deployment of private `t3.micro` EC2 instances.
- Creation of a reusable custom AMI.
- Creation of a standardized Launch Template.
- Successful provisioning of additional application instances.
- Three running application instances observed across two Availability Zones.
- Successful EC2 infrastructure status checks.

[View Compute Implementation Evidence](./screenshots/phase4-compute/)

[View Auto Scaling Implementation Evidence](./screenshots/phase6-auto-scaling/)

---

## 6️⃣ Python Application Deployment & Backend Engineering

SecureTrack was developed and deployed as a Python-based cybersecurity incident tracking application.

The application combines a web application framework, database integration components, environment-based configuration, and incident management functionality.

### Technologies and Frameworks

| Technology | Version / Implementation |
| --- | --- |
| Python | Application Programming Language |
| Flask | 3.0.3 |
| Flask-SQLAlchemy | 3.1.1 |
| SQLAlchemy | 2.0.30 |
| psycopg2-binary | 2.9.9 |
| python-dotenv | 1.0.1 |
| Gunicorn | 22.0.0 — Installed Dependency |
| PostgreSQL | Relational Database Engine |
| SQLite | Local Development Database |

### Technical Competencies

- Python Application Deployment.
- Flask Application Configuration.
- Backend Application Architecture.
- Application Dependency Management.
- Python Virtual Environments.
- Application Configuration Management.
- Environment-Based Configuration.
- Object Relational Mapping.
- Relational Database Integration.
- Database Driver Configuration.
- HTTP Application Processing.
- Application Network Binding.
- Application Port Configuration.
- Application Runtime Troubleshooting.
- Web Application Health Validation.
- Incident Management Application Design.
- Application Deployment Documentation.

### Application Structure

```text
app/
├── app.py
├── models.py
├── config.py
├── database.py
└── requirements.txt
```

### Application Functional Capabilities

The SecureTrack application interface supports cybersecurity incident management workflows, including:

- Incident dashboard visualization.
- Incident classification.
- Incident severity management.
- Incident status tracking.
- Incident creation.
- Incident viewing.
- Incident editing.
- Incident deletion.
- Incident filtering.
- Security source categorization.

The successful deployment demonstrates practical integration between application code and AWS infrastructure.

Gunicorn was installed as an application dependency, while the captured runtime validation used Flask's development server.

Production-grade WSGI serving remains part of the application hardening roadmap.

[Explore the Application Source Code](./app/)

[View the Deployed Application Dashboard](./screenshots/phase5-load-balancing/app-running-alb.png)

---

## 7️⃣ Database Engineering & Amazon RDS

SecureTrack incorporates Amazon RDS PostgreSQL as its intended centralized persistent data layer.

The database infrastructure was designed to operate independently of individual application instances.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Amazon RDS | Managed Relational Database Infrastructure |
| PostgreSQL | Relational Database Engine |
| PostgreSQL Client | Database Connectivity Validation |
| DB Subnet Group | Dedicated Database Network Placement |
| SQL | Database Administration Operations |
| SQLAlchemy | Application Data Models and ORM |
| Psycopg2 | PostgreSQL Database Adapter |
| AWS Secrets Manager | Centralized Credential Storage |
| TLS | Encrypted Database Client Communication |

### Technical Competencies

- Amazon RDS Provisioning.
- PostgreSQL Database Configuration.
- Relational Database Concepts.
- Database Subnet Group Configuration.
- Private Database Architecture.
- Database Network Security.
- Database Authentication.
- PostgreSQL Client Administration.
- SQL Database Creation.
- Database Connectivity Troubleshooting.
- Database Connection Configuration.
- Application-to-Database Integration.
- Encrypted Database Communication.
- Managed Database Architecture.
- Database Availability Planning.
- Shared Application State Architecture.
- Database Lifecycle Considerations.

### Practical Implementation Results

| Validation Area | Result |
| --- | --- |
| RDS PostgreSQL Deployment | Successful |
| Database Instance | securetrack-rds-postgres |
| Database Instance Class | db.m7g.large |
| PostgreSQL Server Version | 15.7 |
| PostgreSQL Client Version | 15.16 |
| Database Name | securetrack |
| PostgreSQL Port | TCP 5432 |
| Database Authentication | Successful |
| EC2-to-RDS Connectivity | Successful |
| Observed Connection Encryption | TLS 1.2 |

The deployment successfully demonstrated the connectivity requirements between private application infrastructure and a managed relational database.

Shared PostgreSQL persistence across every application target remains an additional validation requirement.

[View Database Implementation Evidence](./screenshots/phase3-database/)

[View PostgreSQL Connectivity Validation](./screenshots/phase4-compute/app-connected-rds.png)

---

## 8️⃣ Load Balancing & Application Delivery

The SecureTrack presentation layer was implemented using AWS Elastic Load Balancing.

This provided centralized public application access while maintaining private EC2 application infrastructure.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Elastic Load Balancing | Managed Application Traffic Distribution |
| Application Load Balancer | Layer 7 Application Delivery |
| ALB Listener | Public HTTP Listener |
| Target Group | Backend Application Target Management |
| Health Checks | Application Endpoint Availability Validation |
| HTTP | Web Application Communication |
| Security Groups | Controlled ALB-to-EC2 Communication |
| DNS | Public Application Entry Point |

### Technical Competencies

- Application Load Balancer Deployment.
- Internet-Facing Application Architecture.
- Layer 7 Traffic Routing.
- HTTP Listener Configuration.
- Target Group Configuration.
- EC2 Target Registration.
- Health Check Configuration.
- Application Availability Validation.
- Public-to-Private Traffic Routing.
- Multi-AZ Load Balancing.
- Application Port Mapping.
- Backend Communication Troubleshooting.
- HTTP Response Analysis.
- Application Delivery Troubleshooting.
- Centralized Application Access Design.

### Practical Implementation Results

The Application Load Balancer was successfully configured using:

- HTTP listener on TCP port 80.
- Backend application communication on TCP port 5000.
- Multi-AZ public subnet deployment.
- Private EC2 application targets.
- Application-level health checks.

The implementation successfully progressed from an unhealthy application target to a healthy application delivery environment.

The SecureTrack dashboard was subsequently accessed through the public ALB DNS endpoint.

[View Load Balancing Implementation Evidence](./screenshots/phase5-load-balancing/)

---

## 9️⃣ Infrastructure Automation & Auto Scaling

Although the initial SecureTrack infrastructure was provisioned manually through the AWS Management Console, I introduced automated compute provisioning through Amazon EC2 Auto Scaling.

This established the foundation for transitioning from individually configured servers to standardized infrastructure capacity management.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Custom AMI | Reusable Application Server Environment |
| EC2 Launch Template | Standardized Instance Configuration |
| EC2 Auto Scaling Group | Automated Compute Capacity Management |
| Application Load Balancer | Application Traffic Distribution |
| Target Group | Application Target Registration |
| CloudWatch | Metrics Supporting Future Scaling Strategies |

### Technical Competencies

- Reusable Infrastructure Design.
- Infrastructure Standardization.
- Automated EC2 Provisioning.
- Amazon Machine Image Creation.
- EC2 Launch Template Management.
- Auto Scaling Group Configuration.
- Minimum Capacity Configuration.
- Desired Capacity Configuration.
- Maximum Capacity Configuration.
- Multi-AZ Instance Provisioning.
- Horizontal Scaling Architecture.
- Automated Target Registration Concepts.
- Instance Replacement Architecture.
- Application Infrastructure Redundancy.
- Capacity Management.
- Infrastructure Reproducibility.
- Automated Infrastructure Lifecycle Foundations.

### Practical Implementation Results

| Capacity or Validation Indicator | Result |
| --- | --- |
| Minimum Capacity | 2 Instances |
| Desired Capacity | 2 Instances |
| Maximum Capacity | 4 Instances |
| Running Application Instances Observed | 3 |
| Registered Application Targets | 3 |
| Healthy Application Targets | 3 |
| Unhealthy Application Targets | 0 |
| Healthy Target Ratio at Validation | 100% |
| Availability Zones | 2 |

The implementation demonstrates successful automated compute provisioning and application-layer redundancy.

Metric-driven scaling policies, automated image creation, Infrastructure as Code, and continuous deployment represent the next stage of infrastructure automation.

[View Auto Scaling Implementation Evidence](./screenshots/phase6-auto-scaling/)

---

## 🔟 High Availability & Resilient Infrastructure Design

High availability was a fundamental architectural consideration throughout SecureTrack.

Rather than designing the infrastructure around a single publicly accessible application server, I implemented a distributed network and compute architecture.

### Technical Competencies

- Multi-AZ Architecture.
- Application Redundancy.
- High Availability Design.
- Fault Tolerance Planning.
- Single Point of Failure Identification.
- Distributed Compute Architecture.
- Application Health Monitoring.
- Infrastructure Recovery Strategy.
- Instance Replacement Design.
- Shared Application State Concepts.
- Database Availability Planning.
- Availability and Cost Trade-Off Analysis.
- Resilience Architecture Evaluation.
- Infrastructure Dependency Management.

### Architectural Implementation

| Infrastructure Layer | Availability Strategy |
| --- | --- |
| Networking | Subnets Distributed Across Two Availability Zones |
| Presentation | Multi-AZ Application Load Balancer |
| Application | Multiple EC2 Application Instances |
| Compute Management | EC2 Auto Scaling Group |
| Application Health | Target Group Health Checks |
| Database Placement | Multi-AZ DB Subnet Group |
| Compute Recovery | Custom AMI and Launch Template |

The SecureTrack implementation establishes a strong foundation for application-layer resilience.

Complete end-to-end high availability also depends on verified database failover capabilities, consistent application state, supporting network service resilience, and controlled failure testing.

These additional requirements are included in the project's future engineering roadmap.

---

## 1️⃣1️⃣ Infrastructure Troubleshooting & Incident Resolution

One of the most significant competencies demonstrated throughout SecureTrack was systematic infrastructure troubleshooting.

During the implementation, I encountered an application delivery issue in which the EC2 application target was classified as unhealthy by the Application Load Balancer.

Rather than recreating the infrastructure without investigation, I analyzed the complete application communication path.

### Technical Competencies

- Cloud Infrastructure Troubleshooting.
- Network Connectivity Investigation.
- Application Process Validation.
- Linux Application Diagnostics.
- TCP Port Troubleshooting.
- Security Group Analysis.
- Application Network Binding Analysis.
- HTTP Request and Response Analysis.
- Load Balancer Health Check Troubleshooting.
- Target Group Health Investigation.
- PostgreSQL Connectivity Troubleshooting.
- Infrastructure Dependency Analysis.
- Technical Evidence Collection.
- Root Cause Investigation.
- Corrective Action Validation.
- Incident Resolution Documentation.

### Troubleshooting Methodology

```text
Identify the Problem
        |
        v
Collect Technical Evidence
        |
        v
Investigate Infrastructure Dependencies
        |
        v
Analyze Potential Root Causes
        |
        v
Apply Corrective Actions
        |
        v
Validate Infrastructure Recovery
        |
        v
Document Results and Lessons
```

### Demonstrated Incident Resolution

| Validation Stage | Healthy Targets | Unhealthy Targets |
| --- | ---: | ---: |
| Initial ALB Integration | 0 | 1 |
| After Troubleshooting | 1 | 0 |
| After Auto Scaling | 3 | 0 |

The documented progression demonstrates my ability to investigate infrastructure integration issues, restore functional application delivery, and validate operational results.

The exact isolated cause of the initial health check failure was not independently captured.

[View Initial Health Check Failure](./screenshots/phase5-load-balancing/target-health-check-failed.png)

[View Successful Health Check Recovery](./screenshots/phase5-load-balancing/target-healthy.png)

---

## 1️⃣2️⃣ Monitoring, Observability & Cloud Operations

Following the successful infrastructure deployment, I explored Amazon CloudWatch to establish visibility into resource utilization and application delivery behavior.

This allowed me to move beyond basic infrastructure status validation toward operational performance analysis.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| Amazon CloudWatch | Infrastructure Metrics Analysis |
| EC2 Monitoring | Compute Resource Utilization |
| ALB Monitoring | Application Delivery Metrics |
| Application Logs | HTTP Response Analysis |
| Target Group Health Checks | Application Availability Validation |
| EC2 Status Checks | Infrastructure Health Validation |

### Metrics Analyzed

| CloudWatch Metric | Operational Purpose |
| --- | --- |
| CPUUtilization | Evaluate Compute Resource Usage |
| RequestCount | Monitor Application Request Activity |
| TargetResponseTime | Observe Backend Response Behavior |
| HTTPCode_Target_2XX_Count | Monitor Successful Application Responses |

### Technical Competencies

- AWS Infrastructure Monitoring.
- Amazon CloudWatch Metrics Exploration.
- EC2 CPU Utilization Analysis.
- Application Load Balancer Monitoring.
- Application Request Monitoring.
- HTTP Response Monitoring.
- Application Response Time Analysis.
- Infrastructure Performance Interpretation.
- Application Log Analysis.
- Monitoring-Based Troubleshooting.
- Operational Health Validation.
- Capacity Planning Foundations.
- Metric Correlation Concepts.
- Observability Architecture Design.

### Practical Implementation

The CloudWatch observations provided visibility into compute utilization, application traffic, response behavior, and successful HTTP responses.

The implementation also established requirements for future operational improvements, including:

- CloudWatch Alarms.
- Centralized logging.
- CloudWatch Dashboards.
- SNS notifications.
- Application error monitoring.
- Database performance monitoring.
- Metric-driven Auto Scaling.

These additional capabilities are part of the future observability roadmap rather than completed monitoring integrations.

[View CloudWatch Implementation Evidence](./screenshots/phase7-monitoring/)

---

## 1️⃣3️⃣ AWS Cost Management & FinOps

SecureTrack provided practical experience in evaluating the financial implications of AWS infrastructure decisions.

Rather than focusing exclusively on technical functionality, I also investigated resource consumption, unexpected expenditure, and infrastructure lifecycle considerations.

### Technologies and Services

| Technology | Practical Implementation |
| --- | --- |
| AWS Cost Management | Financial Visibility |
| AWS Cost Anomaly Detection | Unexpected Expenditure Analysis |
| Amazon EBS | Persistent Storage Cost Analysis |
| Amazon EC2 | Compute Cost Considerations |
| Amazon VPC | Networking Cost Considerations |
| Amazon RDS | Managed Database Cost Considerations |
| AWS Secrets Manager | Credential Storage Cost Considerations |

### Technical Competencies

- AWS Cost Analysis.
- Cloud Financial Management.
- FinOps Foundations.
- Cost Anomaly Investigation.
- AWS Resource Consumption Analysis.
- Persistent Infrastructure Cost Identification.
- Storage Cost Awareness.
- Infrastructure Rightsizing Considerations.
- Compute Capacity Cost Evaluation.
- Network Infrastructure Cost Analysis.
- Resource Lifecycle Management.
- Infrastructure Cleanup Planning.
- Cloud Cost Optimization Strategy.
- Availability-to-Cost Trade-Off Analysis.
- Financial Governance Foundations.

### Practical Implementation Results

| Financial Indicator | Reported Result |
| --- | --- |
| Cost Anomalies Analyzed | 4 |
| Reported Total Anomaly Impact | $2.94 USD |
| Reported Total Spend | $3.30 USD |
| Largest Anomaly Contributor | Amazon EBS |
| EBS Share of Total Anomaly Impact | Approximately 84.4% |

The financial analysis identified the importance of reviewing independently billable AWS resources, including storage volumes, snapshots, networking infrastructure, databases, and stored secrets.

The reported financial values originate from the original project cost analysis.

They do not represent a verified monthly operating cost or measured cost savings.

---

## 1️⃣4️⃣ Git, GitHub & Technical Documentation

Technical documentation and source code management were essential components of the SecureTrack project.

Rather than presenting only the final result, I documented the infrastructure progressively throughout its implementation lifecycle.

### Technologies and Tools

| Technology | Practical Implementation |
| --- | --- |
| Git | Distributed Version Control |
| GitHub | Source Code Repository and Technical Portfolio |
| Markdown | Technical Documentation |
| Visual Studio Code | Development and Documentation Environment |
| Architecture Diagrams | Infrastructure Visualization |
| AWS Console Screenshots | Implementation Evidence |

### Technical Competencies

- Git Version Control.
- GitHub Repository Management.
- Git Repository Cloning.
- Git Staging.
- Git Commit Management.
- Git Remote Repository Synchronization.
- Source Code Organization.
- Technical README Development.
- Cloud Architecture Documentation.
- Infrastructure Configuration Documentation.
- Screenshot-Based Technical Validation.
- Engineering Decision Documentation.
- Incident Troubleshooting Documentation.
- Professional Portfolio Development.

### Documentation Results

The SecureTrack repository includes:

- Application source code.
- Global AWS architecture diagram.
- Infrastructure deployment documentation.
- Eight documented implementation phases.
- Thirty-six infrastructure screenshots.
- Technical challenges and solutions.
- Operational observations.
- Architectural trade-offs.
- Future engineering improvement roadmap.

### Repository Structure

```text
securetrack-aws-3tier/
│
├── app/
├── docs/
├── screenshots/
│   ├── phase1-networking/
│   ├── phase2-security/
│   ├── phase3-database/
│   ├── phase4-compute/
│   ├── phase5-load-balancing/
│   ├── phase6-auto-scaling/
│   └── phase7-monitoring/
│
├── architecture-diagram.png
├── .gitignore
└── README.md
```

The documentation provides a structured record of the architecture design, implementation process, troubleshooting experience, operational validation, and engineering decisions.

---

## 1️⃣5️⃣ Cloud Engineering & Professional Engineering Practices

Beyond the individual technical technologies, SecureTrack demonstrates the application of broader engineering principles.

### Engineering Competencies

- Requirements Analysis.
- Architectural Planning.
- Technical Decision-Making.
- Infrastructure Dependency Identification.
- Structured Problem-Solving.
- Risk Identification.
- Security-First Infrastructure Design.
- Operational Readiness Assessment.
- Availability Planning.
- Scalability Planning.
- Technical Trade-Off Evaluation.
- Infrastructure Cost Awareness.
- Resource Lifecycle Planning.
- Systematic Troubleshooting.
- Technical Communication.
- Continuous Improvement.
- Independent Technical Research.
- Practical Infrastructure Validation.
- Professional Technical Documentation.

The project reinforced the importance of approaching infrastructure engineering as a complete system rather than a collection of independently configured services.

---

# ☁️ AWS Services Demonstrated

The following table summarizes the principal AWS services and infrastructure components used throughout the SecureTrack implementation.

| AWS Service or Component | Category | Practical Application |
| --- | --- | --- |
| Amazon VPC | Networking | Dedicated Cloud Network |
| Amazon VPC Subnets | Networking | Multi-AZ Network Segmentation |
| VPC Route Tables | Networking | Layer-Specific Traffic Routing |
| Internet Gateway | Networking | Public Internet Connectivity |
| NAT Gateway | Networking | Private Outbound Connectivity |
| AWS Security Groups | Security | Infrastructure Access Control |
| AWS IAM | Security | EC2 Identity and Authorization |
| AWS KMS | Security | Managed Encryption of Stored Secrets |
| AWS Secrets Manager | Security | Centralized Credential Storage |
| AWS Systems Manager | Operations | Secure Infrastructure Administration |
| Session Manager | Operations | Private EC2 Remote Access |
| Amazon EC2 | Compute | Application Hosting |
| Amazon EBS | Storage | EC2 Persistent Block Storage |
| Amazon Machine Image | Compute | Reusable Server Image |
| EC2 Launch Template | Compute | Standardized Instance Provisioning |
| Amazon EC2 Auto Scaling | Scalability | Automated Compute Capacity Management |
| Elastic Load Balancing | Networking | Centralized Application Delivery |
| Application Load Balancer | Networking | Layer 7 Traffic Distribution |
| Target Groups | Networking | Backend Target Registration and Health |
| Amazon RDS | Database | Managed PostgreSQL Infrastructure |
| Amazon CloudWatch | Observability | Infrastructure and Application Metrics |
| AWS Cost Management | FinOps | Cloud Financial Visibility |
| AWS Cost Anomaly Detection | FinOps | Unexpected Expenditure Analysis |

These services and infrastructure components were integrated within a single AWS application environment.

---

# 📊 Technical Competency Matrix

The following matrix summarizes the relationship between technical competencies, practical implementation, and supporting evidence.

| Technical Domain | Competencies Demonstrated | Practical Evidence |
| --- | --- | --- |
| Cloud Architecture | 3-Tier and Multi-AZ Design | Global Architecture Diagram |
| Cloud Networking | VPC, Subnets, Routing and NAT | Phase 1 |
| Cloud Security | IAM, Security Groups and Secrets | Phase 2 |
| Database Engineering | RDS and PostgreSQL Connectivity | Phase 3 and Phase 4 |
| Linux Administration | Private Server Configuration | Phase 4 |
| Application Deployment | Python and Flask | Phase 4 |
| Load Balancing | ALB, Listeners and Target Groups | Phase 5 |
| Troubleshooting | Failed Health Check Investigation | Phase 5 |
| Infrastructure Standardization | Custom AMI and Launch Template | Phase 6 |
| Infrastructure Automation | EC2 Auto Scaling | Phase 6 |
| High Availability Design | Multi-AZ Application Deployment | Phase 6 |
| Observability | CloudWatch Metrics Analysis | Phase 7 |
| FinOps | Cost Anomaly Analysis | Phase 7 |
| Version Control | Git and GitHub | Project Repository |
| Technical Documentation | Eight Phases and 36 Screenshots | README and Supporting Evidence |
| Engineering Practices | Architecture Decisions and Problem-Solving | Challenges and Solutions |

---

# ⚙️ DevOps Engineering Capabilities

SecureTrack demonstrates several foundational DevOps engineering capabilities.

Although the initial implementation was primarily provisioned manually, the project introduced important architectural mechanisms that support future end-to-end automation.

## DevOps Capabilities Demonstrated

| DevOps Capability | Implementation |
| --- | --- |
| Infrastructure Provisioning | AWS Cloud Infrastructure Deployment |
| Application Deployment | Python/Flask Deployment on EC2 |
| Dependency Management | Python Requirements File |
| Infrastructure Standardization | Custom Amazon Machine Image |
| Reusable Configuration | EC2 Launch Template |
| Automated Compute Provisioning | EC2 Auto Scaling |
| Application Delivery | AWS Application Load Balancer |
| Infrastructure Security | IAM and Security Groups |
| Credential Management | AWS Secrets Manager |
| Remote Operations | AWS Systems Manager |
| Infrastructure Monitoring | Amazon CloudWatch |
| Incident Resolution | ALB Health Check Troubleshooting |
| Version Control | Git and GitHub |
| Operational Documentation | Structured Technical README |
| Infrastructure Cost Awareness | AWS Cost Anomaly Detection |

These capabilities provide a practical foundation for more advanced DevOps workflows involving Infrastructure as Code, continuous integration, continuous delivery, container orchestration, and automated infrastructure validation.

---

# 🔐 DevSecOps Engineering Foundations

Security was considered throughout the SecureTrack infrastructure lifecycle.

The project established several important DevSecOps foundations.

| Security Principle | SecureTrack Implementation |
| --- | --- |
| Network Segmentation | Dedicated Public and Private Subnets |
| Least Privilege Design | Dedicated Roles and Restricted Network Access |
| Identity-Based Administration | AWS Systems Manager |
| Reduced Attack Surface | No Public IP on Initial Application Instance |
| Secure Administrative Access | No Public SSH Required |
| Instance Metadata Protection | IMDSv2 Required |
| Centralized Secret Storage | AWS Secrets Manager |
| Encryption at Rest for Secrets | AWS-Managed KMS Key |
| Database Transport Encryption | TLS 1.2 Observed |
| Infrastructure Security Documentation | Dedicated Security Implementation Phase |

These security mechanisms establish a foundation for introducing automated security validation, vulnerability scanning, policy enforcement, and secure CI/CD workflows in future project iterations.

---

# 📈 Demonstrated Skills vs. Future Engineering Capabilities

An important part of professional engineering documentation is distinguishing completed practical implementations from future development objectives.

## Successfully Implemented and Demonstrated

| Capability | Status |
| --- | --- |
| AWS 3-Tier Infrastructure | Implemented |
| Multi-AZ Networking | Implemented |
| VPC and Subnet Configuration | Implemented |
| Private EC2 Deployment | Implemented |
| AWS IAM Role Integration | Implemented |
| Security Group Configuration | Implemented |
| AWS Systems Manager Access | Validated |
| AWS Secrets Manager Storage | Implemented |
| Amazon RDS PostgreSQL | Provisioned |
| PostgreSQL Connectivity | Validated |
| Python/Flask Application Deployment | Validated |
| Application Load Balancer | Implemented |
| Application Health Check Troubleshooting | Resolved |
| Custom AMI Creation | Implemented |
| EC2 Launch Template | Implemented |
| EC2 Auto Scaling | Implemented |
| Multi-Instance Application Delivery | Validated |
| Amazon CloudWatch Monitoring | Explored and Validated |
| AWS Cost Anomaly Detection | Analyzed |
| GitHub Technical Documentation | Completed for the Manual Implementation |

## Future Implementation and Validation Roadmap

| Technology or Capability | Planned Application |
| --- | --- |
| Terraform | Complete Infrastructure as Code Implementation |
| GitHub Actions | Continuous Integration and Continuous Deployment |
| Docker | Application Containerization |
| Amazon ECR | Container Image Management |
| Amazon ECS / Fargate | Managed Container Deployment |
| Kubernetes / Amazon EKS | Potential Container Orchestration Evolution |
| Packer or EC2 Image Builder | Automated AMI Creation |
| AWS Certificate Manager | HTTPS Certificate Management |
| Amazon Route 53 | Custom Application Domain and DNS Management |
| AWS WAF | Web Application Protection |
| CloudWatch Agent | Enhanced Instance-Level Monitoring |
| CloudWatch Alarms | Proactive Infrastructure Alerting |
| Amazon SNS | Operational Notifications |
| AWS Budgets | Financial Threshold Monitoring |
| Secrets Manager Runtime Integration | Automated and Authorized Secret Retrieval |
| Automated Security Scanning | DevSecOps Pipeline Integration |
| Automated Testing | Application and Infrastructure Validation |
| Load Testing | Application Performance and Scaling Validation |
| Controlled Failure Testing | Infrastructure Resilience Validation |
| Shared Database Validation | PostgreSQL Data Consistency Across Targets |

These technologies and capabilities represent the next evolution of SecureTrack.

They are not presented as completed implementations within the current manually deployed version.

---

# 🎯 Professional Role Alignment

The competencies demonstrated throughout SecureTrack are relevant to several cloud infrastructure and DevOps engineering roles.

| Professional Role | Relevant Demonstrated Competencies |
| --- | --- |
| AWS Cloud Engineer | AWS Networking, Compute, Security, Databases and Monitoring |
| Cloud Architect | Architecture Design, Multi-AZ Infrastructure, Security and Scalability |
| Solutions Architect | Service Integration, Architectural Decisions and Infrastructure Trade-Offs |
| DevOps Engineer | Application Deployment, Auto Scaling, Infrastructure Standardization and Troubleshooting |
| DevSecOps Engineer | Cloud Security, IAM, Secrets Management and Secure Administration Foundations |
| Cloud Infrastructure Engineer | EC2, VPC, ALB, RDS and Infrastructure Lifecycle Management |
| Linux Systems Administrator | Linux Administration, Application Deployment and Remote Infrastructure Management |
| Cloud Operations Engineer | Monitoring, Health Validation, Troubleshooting and Cost Management |
| Site Reliability Engineer | Application Health Monitoring, Resilience Design and Incident Investigation Foundations |
| Platform Engineer | Reusable Compute Infrastructure and Standardized Provisioning Foundations |

The SecureTrack project provides practical evidence of competencies relevant to these professional roles.

It also establishes a clear roadmap for developing more advanced automation, reliability engineering, and production infrastructure capabilities.

---

# ⭐ Overall Technical Competency Summary

SecureTrack demonstrates my ability to combine multiple cloud engineering disciplines within a single integrated AWS infrastructure.

Through this project, I strengthened my technical capabilities across:

- AWS Cloud Architecture.
- Cloud Networking.
- Cloud Security.
- DevSecOps Foundations.
- Linux Systems Administration.
- Amazon EC2 Engineering.
- Python Application Deployment.
- Relational Database Integration.
- Application Load Balancing.
- Infrastructure Automation.
- High Availability Architecture.
- Horizontal Scalability.
- Cloud Infrastructure Troubleshooting.
- Operational Monitoring.
- Observability Foundations.
- Cloud Financial Management.
- FinOps Principles.
- Git Version Control.
- Technical Documentation.

The project demonstrates more than familiarity with individual AWS services.

It reflects my ability to understand infrastructure dependencies, make informed architectural decisions, deploy interconnected cloud services, investigate technical failures, validate operational outcomes, and identify opportunities for continuous improvement.

SecureTrack represents a practical foundation for my continued work in Cloud Architecture, DevOps Engineering, DevSecOps, Infrastructure Automation, and production-oriented cloud infrastructure.

---


# 🚀 Future Improvements & DevOps Roadmap — From Manual AWS Infrastructure to Fully Automated Cloud Architecture

## Vision and Continuous Improvement

The successful implementation of SecureTrack represents the completion of the initial manual AWS infrastructure deployment.

Throughout this project, I designed, deployed, secured, integrated, troubleshot, scaled, and monitored a functional AWS 3-tier application infrastructure.

However, my long-term objective extends beyond manually configuring cloud resources through the AWS Management Console.

The next evolution of SecureTrack will focus on transforming the existing infrastructure into a reproducible, automated, secure, observable, and production-oriented cloud environment.

The initial implementation established the architectural foundation required for this transformation.

Future iterations will introduce advanced engineering practices across:

- Infrastructure as Code.
- Continuous Integration and Continuous Deployment.
- Application containerization.
- Cloud-native architecture.
- Infrastructure security automation.
- Advanced observability.
- Automated scalability.
- Resilience engineering.
- Disaster recovery.
- Cloud financial management.
- Infrastructure lifecycle automation.

The ultimate objective is to demonstrate how a manually implemented cloud architecture can progressively evolve into a mature DevOps and Cloud Engineering platform.

All enhancements described in this section represent planned implementations or additional validation activities unless explicitly identified as completed.

---

## 🗺️ SecureTrack Evolution Roadmap

| Project Version | Primary Focus | Technologies | Status |
| --- | --- | --- | --- |
| SecureTrack V1 | Manual AWS Infrastructure Deployment | VPC, EC2, RDS, ALB, IAM, Auto Scaling, CloudWatch | Completed |
| SecureTrack V2 | Infrastructure as Code | Terraform | Planned |
| SecureTrack V3 | CI/CD and Security Automation | GitHub Actions, Automated Testing, Security Scanning | Planned |
| SecureTrack V4 | Containerized Application Architecture | Docker, Amazon ECR, Amazon ECS Fargate | Planned |
| SecureTrack V5 | Advanced Cloud-Native Architecture | Kubernetes, Amazon EKS, Helm, GitOps | Potential Future Evolution |

Each version builds upon the engineering experience and architectural foundations established during the previous implementation.

The objective is not to introduce additional technologies unnecessarily, but to evaluate how each technology can improve infrastructure reproducibility, operational efficiency, security, scalability, and maintainability.

---

## 1️⃣ Future Improvement — Infrastructure as Code Using Terraform

### Current Implementation

The initial SecureTrack infrastructure was provisioned manually through the AWS Management Console.

This approach allowed me to understand the responsibilities, dependencies, and configuration requirements of each AWS service.

However, manual infrastructure provisioning introduces several operational limitations:

- Repetitive configuration procedures.
- Increased deployment time.
- Greater risk of configuration inconsistencies.
- Limited infrastructure reproducibility.
- Increased difficulty when managing multiple environments.
- Potential infrastructure configuration drift.
- More complex infrastructure lifecycle management.

### Proposed Improvement

The first major evolution of SecureTrack will involve rebuilding the complete AWS infrastructure using Terraform.

Terraform will provide a declarative Infrastructure as Code approach through which infrastructure resources can be defined, reviewed, versioned, provisioned, and managed systematically.

The Terraform implementation will cover:

- Amazon VPC.
- Public and private subnets.
- Internet Gateway.
- NAT Gateway.
- Route tables and associations.
- Security Groups.
- IAM roles and instance profiles.
- Amazon EC2.
- EC2 Launch Templates.
- EC2 Auto Scaling Groups.
- Application Load Balancer.
- Target Groups and listeners.
- Amazon RDS PostgreSQL.
- AWS Secrets Manager resources.
- Amazon CloudWatch monitoring resources.
- AWS Certificate Manager integration.
- Amazon Route 53 integration where applicable.

---

### Proposed Terraform Repository Structure

```text
securetrack-terraform/
│
├── bootstrap/
│   └── remote-state/
│
├── modules/
│   ├── networking/
│   ├── security/
│   ├── iam/
│   ├── compute/
│   ├── database/
│   ├── load-balancing/
│   ├── auto-scaling/
│   ├── secrets/
│   ├── monitoring/
│   └── dns/
│
├── environments/
│   ├── dev/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── terraform.tfvars
│   │   ├── outputs.tf
│   │   └── backend.tf
│   │
│   ├── staging/
│   └── production/
│
├── .github/
│   └── workflows/
│
├── scripts/
├── docs/
├── .gitignore
└── README.md
```

The proposed modular organization will separate infrastructure responsibilities and improve configuration reuse.

Environment-specific configurations will allow infrastructure capacity, availability requirements, and financial constraints to be managed independently.

---

### Terraform Engineering Objectives

The Terraform implementation will introduce:

- Declarative infrastructure provisioning.
- Reusable infrastructure modules.
- Environment-specific configuration.
- Infrastructure dependency management.
- Infrastructure configuration versioning.
- Remote state management.
- State locking.
- Infrastructure change reviews.
- Repeatable environment creation.
- Controlled infrastructure destruction.
- Infrastructure drift detection.

The proposed remote state architecture will use Amazon S3 with encryption, versioning, restricted access, and supported state-locking mechanisms.

Sensitive values must be protected because Terraform state can contain confidential infrastructure information.

---

### Proposed Terraform Workflow

```text
Infrastructure Requirements
             |
             v
     Terraform Configuration
             |
             v
       terraform fmt
             |
             v
       terraform init
             |
             v
     terraform validate
             |
             v
       terraform plan
             |
             v
      Infrastructure Review
             |
             v
       terraform apply
             |
             v
      AWS Infrastructure
             |
             v
    Post-Deployment Validation
```

Infrastructure changes will be reviewed before execution.

Production infrastructure changes and destructive operations will require explicit authorization.

---

### Expected Engineering Benefits

- Improved infrastructure reproducibility.
- Reduced repetitive manual configuration.
- More consistent environment provisioning.
- Improved infrastructure maintainability.
- Better infrastructure change visibility.
- Simplified infrastructure lifecycle management.
- Improved collaboration through version-controlled infrastructure definitions.
- Stronger foundations for DevOps automation.

The Terraform implementation represents the primary next step in the SecureTrack engineering roadmap.

---

## 2️⃣ Future Improvement — CI/CD Automation Using GitHub Actions

### Current Implementation

The initial SecureTrack application was deployed manually within the EC2 environment.

Although the application deployment was successful, the process required direct infrastructure administration and manual application configuration.

As the project evolves, application changes should be validated and deployed through a standardized delivery process.

### Proposed Improvement

I plan to introduce Continuous Integration and Continuous Deployment using GitHub Actions.

The CI/CD architecture will automate application validation, infrastructure configuration validation, security analysis, deployment preparation, and controlled application delivery.

The objective is to reduce manual deployment operations while improving consistency and traceability.

---

### Proposed Continuous Integration Workflow

The Continuous Integration pipeline will include:

1. Source code checkout.
2. Python environment configuration.
3. Application dependency installation.
4. Code formatting validation.
5. Static code analysis.
6. Unit test execution.
7. Integration test execution.
8. Dependency vulnerability scanning.
9. Secret scanning.
10. Build artifact preparation.

Application changes that fail required validation checks should not progress to the deployment stage.

---

### Proposed Continuous Deployment Workflow

The Continuous Deployment pipeline will include:

1. Retrieve the validated application artifact.
2. Authenticate securely with AWS.
3. Deploy the application to the selected environment.
4. Validate infrastructure availability.
5. Execute application health checks.
6. Perform application smoke tests.
7. Verify deployment results.
8. Initiate rollback procedures when required.
9. Record deployment outcomes.

Deployment strategies may include EC2 instance refresh, rolling deployments, or container service deployments, depending on the selected infrastructure version.

---

### Proposed CI/CD Architecture

```text
Developer
    |
    | Git Push / Pull Request
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +-------------------------+
    |                         |
    v                         v
Application Validation   Infrastructure Validation
    |                         |
    v                         v
Security Scanning       Terraform Plan
    |                         |
    +------------+------------+
                 |
                 v
          Deployment Approval
                 |
                 v
           AWS Deployment
                 |
                 v
       Automated Health Checks
                 |
          +------+------+
          |             |
          v             v
       Success       Failure
          |             |
          v             v
       Complete       Rollback
```

---

### Secure AWS Authentication for GitHub Actions

Rather than storing permanent AWS access keys in GitHub repository secrets, the proposed pipeline will use OpenID Connect federation between GitHub Actions and AWS IAM.

This authentication model will allow authorized GitHub Actions workflows to obtain temporary AWS credentials.

The implementation will include:

- GitHub OpenID Connect identity provider configuration.
- Dedicated AWS IAM deployment roles.
- Restricted IAM trust policies.
- Repository-specific authorization conditions.
- Branch or environment-specific access restrictions.
- Least-privilege deployment permissions.
- Environment protection and deployment approvals.

The objective is to establish a secure CI/CD authentication architecture without maintaining permanent AWS access credentials.

---

### Expected Engineering Benefits

- Automated application validation.
- Standardized deployment procedures.
- Improved deployment traceability.
- Reduced manual deployment errors.
- Faster feedback during application development.
- Improved application release consistency.
- Stronger integration between development and infrastructure operations.
- Secure and auditable deployment authorization.

---

## 3️⃣ Future Improvement — Production-Grade Application Runtime

### Current Implementation

During the initial application deployment, SecureTrack was successfully executed using Flask's built-in development server.

Gunicorn was installed as part of the application dependency set.

However, the captured application runtime used the Flask development server with debug mode enabled.

Although this configuration supported application validation, it is not appropriate for production workloads.

### Proposed Improvement

The future implementation will introduce a production-grade WSGI application server using Gunicorn.

The application runtime configuration will include:

- Gunicorn worker configuration.
- Disabled Flask debug mode.
- Controlled application network binding.
- Managed application process execution.
- Automatic process restart.
- Structured application logging.
- Environment-specific configuration.
- Appropriate application timeout settings.
- Graceful application shutdown.
- Dedicated application health endpoints.

For the EC2-based implementation, the application process could be managed using systemd.

---

### Illustrative Gunicorn Configuration

```bash
gunicorn \
  --bind 0.0.0.0:5000 \
  --workers 2 \
  --timeout 60 \
  app:app
```

The worker count and timeout values represent illustrative starting parameters.

They must be adjusted according to available compute resources, memory consumption, application behavior, and performance testing.

---

### Proposed Application Runtime Architecture

```text
Application Load Balancer
             |
             v
       Private EC2 Instance
             |
             v
       systemd Service
             |
             v
      Gunicorn WSGI Server
             |
             v
      SecureTrack Flask App
             |
             v
       Amazon RDS PostgreSQL
```

---

### Expected Engineering Benefits

- Improved application process management.
- More consistent application startup.
- Automatic application restart following process failures.
- Reduced development-mode security exposure.
- Improved operational maintainability.
- Stronger foundations for application performance optimization.

---

## 4️⃣ Future Improvement — Secure HTTPS Application Delivery

### Current Implementation

The initial SecureTrack application was successfully accessed through an internet-facing Application Load Balancer using HTTP on TCP port 80.

Although HTTPS traffic was considered during the initial Security Group configuration, an HTTPS listener and SSL/TLS certificate were not implemented in the captured deployment.

### Proposed Improvement

I plan to introduce encrypted public application communication using:

- AWS Certificate Manager.
- Amazon Route 53.
- A custom application domain.
- HTTPS listener configuration.
- HTTP-to-HTTPS redirection.
- Appropriate TLS security policies.

---

### Proposed HTTPS Architecture

```text
                   Internet Users
                          |
                          v
                 Custom Domain Name
                          |
                          v
                   Amazon Route 53
                          |
                          v
              Application Load Balancer
                          |
          +---------------+---------------+
          |                               |
          v                               v
     HTTP Port 80                   HTTPS Port 443
          |                               |
          v                               v
     Redirect to HTTPS          ACM TLS Certificate
                                          |
                                          v
                                  Application Target Group
                                          |
                                          v
                                  Private Application Servers
```

---

### HTTPS Implementation Objectives

- Provision an appropriate public domain name.
- Request an ACM public certificate.
- Validate domain ownership through DNS.
- Associate the certificate with the ALB HTTPS listener.
- Configure automatic HTTP-to-HTTPS redirection.
- Validate encrypted public application communication.
- Evaluate encryption between the ALB and backend targets according to security requirements.

---

### Expected Engineering Benefits

- Encrypted public application communication.
- Improved protection of sensitive application traffic.
- More professional application delivery.
- Custom domain-based application access.
- Improved alignment with production security requirements.

---

## 5️⃣ Future Improvement — Automated Secrets Management

### Current Implementation

During the initial SecureTrack security implementation, I created a centralized AWS Secrets Manager secret for database credentials.

The project also demonstrated successful PostgreSQL authentication and environment-based database connection configuration.

However, complete automated runtime secret retrieval was not independently validated in the initial implementation.

### Proposed Improvement

The next iteration will integrate authorized runtime credential retrieval using:

- AWS Secrets Manager.
- AWS IAM roles.
- AWS SDK for Python — Boto3.
- Least-privilege IAM policies.
- Secure application configuration.
- Credential rotation mechanisms.

---

### Proposed Runtime Secret Retrieval Architecture

```text
SecureTrack Application
          |
          v
EC2 IAM Role / ECS Task Role
          |
          v
IAM Authorization
          |
          v
AWS Secrets Manager
          |
          v
Authorized Database Credentials
          |
          v
Secure Database Connection
          |
          v
Amazon RDS PostgreSQL
```

---

### Secret Management Objectives

- Eliminate hardcoded database credentials.
- Restrict secret retrieval to authorized application workloads.
- Prevent credentials from entering source control.
- Prevent sensitive information from being embedded in reusable machine images.
- Prevent confidential values from appearing in application logs.
- Implement secure runtime database configuration.
- Evaluate automatic database credential rotation.
- Ensure the application can handle credential changes appropriately.

A dedicated application IAM policy will authorize only the operations and secret resources required by SecureTrack.

---

### Expected Engineering Benefits

- Improved credential security.
- Reduced dependency on manual credential configuration.
- Better secret lifecycle management.
- Improved application provisioning consistency.
- Stronger DevSecOps foundations.
- Improved compatibility with automated deployments.

---

## 6️⃣ Future Improvement — Centralized PostgreSQL Application Persistence

### Current Implementation

The initial SecureTrack deployment successfully demonstrated:

- Amazon RDS PostgreSQL provisioning.
- Private EC2-to-RDS connectivity.
- PostgreSQL authentication.
- Encrypted PostgreSQL client communication.
- Application database creation.

However, the captured dashboard displays a local SQLite mode indicator.

This makes shared application persistence across every application instance an important validation objective for the next project iteration.

### Proposed Improvement

The future implementation will ensure that all application instances use the same centralized Amazon RDS PostgreSQL database.

Production-oriented configuration should prevent unintended fallback to independent local SQLite databases.

---

### Proposed Shared Data Architecture

```text
             Application Load Balancer
                        |
          +-------------+-------------+
          |                           |
          v                           v
   Application Instance A      Application Instance B
          |                           |
          +-------------+-------------+
                        |
                        v
              Shared PostgreSQL Database
                        |
                        v
                Centralized Incident Data
```

---

### Shared Database Validation Objectives

- Configure PostgreSQL consistently across application instances.
- Manage database credentials securely.
- Introduce controlled database schema migrations.
- Validate incident creation through one application instance.
- Retrieve the same incident through another application instance.
- Validate application data consistency across targets.
- Confirm persistence following application instance replacement.
- Prevent unintended local database fallback in production environments.
- Evaluate database connection pooling.
- Configure appropriate PostgreSQL connection security.

Database schema migrations could be managed using Alembic or Flask-Migrate.

---

### Expected Engineering Benefits

- Consistent application data across multiple instances.
- Improved compatibility with horizontal scaling.
- Reduced dependency on local application storage.
- Improved application recovery capabilities.
- Stronger separation between compute and persistent storage.

---

## 7️⃣ Future Improvement — Automated Amazon Machine Image Creation

### Current Implementation

The initial SecureTrack deployment introduced a custom Amazon Machine Image based on the configured application server.

This AMI was subsequently used through an EC2 Launch Template to support Auto Scaling.

Although this approach improved infrastructure standardization, the image creation process was performed manually.

### Proposed Improvement

I plan to evaluate automated machine image creation using HashiCorp Packer or EC2 Image Builder.

The objective is to automate the preparation and validation of reusable application server images.

---

### Proposed Image Build Pipeline

```text
Base Linux Image
        |
        v
Automated Image Build
        |
        v
Operating System Updates
        |
        v
Application Dependency Installation
        |
        v
Application Configuration
        |
        v
Security Validation
        |
        v
Image Testing
        |
        v
Versioned Amazon Machine Image
        |
        v
EC2 Launch Template Update
        |
        v
Controlled Instance Refresh
```

---

### Automated Image Management Objectives

- Standardize operating system configuration.
- Automate application dependency installation.
- Maintain consistent runtime environments.
- Introduce versioned application images.
- Validate images before deployment.
- Prevent sensitive credentials from being embedded in images.
- Establish image retention policies.
- Remove obsolete images and unnecessary snapshots.
- Support controlled application instance replacement.

---

### Expected Engineering Benefits

- Improved infrastructure reproducibility.
- Reduced manual image preparation.
- More consistent application environments.
- Improved patch management.
- Stronger support for immutable infrastructure practices.
- Improved integration with CI/CD workflows.

---

## 8️⃣ Future Improvement — Docker Application Containerization

### Current Implementation

The initial SecureTrack application runs directly within the EC2 operating system environment.

This deployment model provides direct control over the application server but requires the operating system, application dependencies, and runtime configuration to be managed consistently.

### Proposed Improvement

The next architectural evolution will introduce application containerization using Docker.

The objective is to package the SecureTrack application and its runtime dependencies into a standardized container image.

---

### Proposed Containerization Architecture

```text
SecureTrack Source Code
           |
           v
        Dockerfile
           |
           v
      Docker Image
           |
           v
Application Container
           |
           v
PostgreSQL Database
```

---

### Proposed Docker Implementation Objectives

- Create a dedicated Dockerfile.
- Define a consistent Python runtime.
- Package application dependencies.
- Use an appropriate production WSGI server.
- Run the application as a non-root user where practical.
- Keep sensitive credentials outside the container image.
- Configure application health checks.
- Introduce a `.dockerignore` file.
- Optimize container image size.
- Scan container images for known vulnerabilities.
- Validate container behavior locally.
- Prepare container deployment to AWS.

---

### Proposed Local Development Architecture

Docker Compose could be introduced to provide a consistent local development environment.

```text
Developer Environment
          |
          v
      Docker Compose
          |
    +-----+------+
    |            |
    v            v
SecureTrack    PostgreSQL
Container      Container
    |            |
    +-----+------+
          |
          v
Local Application Environment
```

This would simplify local application development and integration testing.

The production deployment would continue to use Amazon RDS as the managed persistent database layer.

---

### Expected Engineering Benefits

- Improved application portability.
- Consistent runtime environments.
- Simplified dependency management.
- Improved deployment reproducibility.
- Reduced environment configuration inconsistencies.
- Stronger compatibility with CI/CD.
- Preparation for managed container orchestration.

---

## 9️⃣ Future Improvement — Amazon ECR Container Image Management

### Proposed Improvement

After containerizing SecureTrack, I plan to introduce Amazon Elastic Container Registry.

Amazon ECR will provide centralized container image storage for the AWS deployment environment.

The container image lifecycle will be integrated with the application CI/CD pipeline.

---

### Proposed ECR Workflow

```text
GitHub Repository
        |
        v
GitHub Actions CI Pipeline
        |
        v
Docker Image Build
        |
        v
Application Tests
        |
        v
Container Security Scanning
        |
        v
Amazon Elastic Container Registry
        |
        v
Container Deployment
```

---

### Container Registry Objectives

- Store validated SecureTrack container images.
- Use versioned or immutable image tags.
- Restrict container registry access through IAM.
- Enable appropriate image vulnerability scanning.
- Establish container image lifecycle policies.
- Remove obsolete container images.
- Support controlled deployment and rollback.
- Integrate container image publishing with GitHub Actions.

---

### Expected Engineering Benefits

- Centralized container image management.
- Improved image traceability.
- More consistent container deployments.
- Improved image security visibility.
- Stronger integration with AWS container services.

---

## 🔟 Future Improvement — Amazon ECS Fargate Architecture

### Architectural Evolution

The current SecureTrack infrastructure uses EC2 instances, custom AMIs, Launch Templates, and EC2 Auto Scaling Groups.

Although this approach provides valuable infrastructure engineering control, it also introduces operating system management and machine image maintenance responsibilities.

A future containerized SecureTrack implementation will evaluate Amazon ECS with AWS Fargate.

This architecture will preserve the main separation between presentation, application, and database layers while changing the application compute model.

---

### Proposed ECS Fargate Architecture

```text
                      Internet Users
                             |
                             v
                       Amazon Route 53
                             |
                             v
                  Application Load Balancer
                     HTTPS / ACM Certificate
                             |
                 +-----------+-----------+
                 |                       |
                 v                       v
          ECS Fargate Task A      ECS Fargate Task B
             Private Subnet A        Private Subnet B
                 |                       |
                 +-----------+-----------+
                             |
                             v
                    Amazon RDS PostgreSQL


          GitHub Actions ---> Amazon ECR
                                   |
                                   v
                         ECS Task Definition
                                   |
                                   v
                             ECS Service
```

---

### Proposed ECS Components

| AWS Component | Intended Responsibility |
| --- | --- |
| Amazon ECS Cluster | Container Workload Organization |
| ECS Task Definition | Application Container Configuration |
| ECS Service | Maintain Desired Running Task Count |
| AWS Fargate | Managed Container Compute |
| Amazon ECR | Container Image Storage |
| Application Load Balancer | Application Traffic Distribution |
| Target Group | Container Task Registration Using IP Targets |
| ECS Service Auto Scaling | Dynamic Container Capacity Management |
| IAM Task Role | Application-Level AWS Permissions |
| IAM Task Execution Role | Container Initialization and Supporting Operations |
| AWS Secrets Manager | Secure Credential Management |
| Amazon CloudWatch | Container Logs and Metrics |
| Amazon RDS | Persistent Application Database |

---

### Proposed ECS Engineering Objectives

- Deploy SecureTrack as containerized workloads.
- Maintain private application network placement.
- Distribute application tasks across multiple Availability Zones.
- Configure ECS service desired capacity.
- Integrate the ECS service with the Application Load Balancer.
- Configure container health checks.
- Implement rolling application deployments.
- Evaluate deployment circuit breakers and rollback mechanisms.
- Integrate application logs with CloudWatch.
- Configure appropriate task CPU and memory resources.
- Implement workload-based service scaling.
- Maintain secure PostgreSQL connectivity.

---

### EC2 vs. ECS Fargate Architecture Comparison

| Engineering Area | Existing EC2 Architecture | Proposed ECS Fargate Architecture |
| --- | --- | --- |
| Application Hosting | EC2 Instances | Container Tasks |
| Operating System Management | Infrastructure Operator | Managed Compute Layer |
| Deployment Artifact | AMI and Application Files | Docker Container Image |
| Application Provisioning | EC2 Launch Template | ECS Task Definition |
| Capacity Management | EC2 Auto Scaling Group | ECS Service Auto Scaling |
| Application Process | Flask / Gunicorn | Containerized Application |
| Image Storage | AMI and EBS Snapshots | Amazon ECR |
| Deployment Strategy | Instance Replacement or Application Update | ECS Service Deployment |
| Monitoring | EC2 and ALB Metrics | ECS, Container and ALB Metrics |
| Database | Amazon RDS PostgreSQL | Amazon RDS PostgreSQL |
| Network Architecture | Private Application Subnets | Private Application Subnets |
| Application Entry Point | Application Load Balancer | Application Load Balancer |

The final architecture selection should be based on workload requirements, operational complexity, team responsibilities, security requirements, and financial considerations.

Containerization and managed compute do not automatically guarantee lower infrastructure costs.

---

### Expected Engineering Benefits

- Reduced direct operating system management.
- Improved application deployment consistency.
- Standardized container-based releases.
- More flexible application resource configuration.
- Improved integration with container CI/CD workflows.
- Simplified application task lifecycle management.
- Stronger foundations for cloud-native application delivery.

---

## 1️⃣1️⃣ Future Improvement — Advanced Kubernetes Architecture

### Long-Term Architectural Exploration

After establishing a functional containerized SecureTrack architecture, I may evaluate Kubernetes as an advanced container orchestration platform.

Amazon Elastic Kubernetes Service would provide a managed Kubernetes control plane for deploying and managing containerized application workloads.

The objective would be to explore more advanced platform engineering and cloud-native operational practices.

Kubernetes is not required for the current SecureTrack application and would be introduced primarily as a separate architectural and engineering learning opportunity.

---

### Potential Kubernetes Technologies

| Technology | Intended Purpose |
| --- | --- |
| Amazon EKS | Managed Kubernetes Control Plane |
| Kubernetes Deployments | Application Workload Management |
| Kubernetes Services | Internal Application Networking |
| AWS Load Balancer Controller | AWS Load Balancer Integration |
| Horizontal Pod Autoscaler | Workload-Based Pod Scaling |
| Helm | Kubernetes Application Packaging |
| ConfigMaps | Non-Sensitive Application Configuration |
| External Secret Integration | Secure Runtime Configuration |
| Prometheus | Metrics Collection |
| Grafana | Operational Dashboards |
| Argo CD | GitOps-Based Deployment |
| Network Policies | Kubernetes Network Access Control |

---

### Potential Kubernetes Architecture

```text
                   Internet Users
                          |
                          v
               Application Load Balancer
                          |
                          v
                 Kubernetes Service
                          |
             +------------+------------+
             |                         |
             v                         v
      SecureTrack Pod A        SecureTrack Pod B
             |                         |
             +------------+------------+
                          |
                          v
                  Amazon RDS PostgreSQL


            GitHub Repository
                    |
                    v
                  CI Pipeline
                    |
                    v
                Amazon ECR
                    |
                    v
                 Argo CD
                    |
                    v
              Amazon EKS Cluster
```

---

### Expected Learning and Engineering Objectives

- Kubernetes application deployment.
- Container orchestration.
- Declarative workload management.
- Kubernetes networking.
- Application configuration management.
- Pod health validation.
- Horizontal Pod Autoscaling.
- GitOps-based application delivery.
- Kubernetes security foundations.
- Advanced platform observability.

This architectural evolution will be evaluated against the additional operational complexity and infrastructure cost associated with Kubernetes.

---

## 1️⃣2️⃣ Future Improvement — Dynamic Scaling and Load Testing

### Current Implementation

The initial SecureTrack deployment successfully established an EC2 Auto Scaling Group with the following capacity configuration:

| Capacity Parameter | Current Configuration |
| --- | --- |
| Minimum Capacity | 2 |
| Desired Capacity | 2 |
| Maximum Capacity | 4 |

The deployment demonstrated multiple healthy application targets and successful automated compute provisioning.

However, a controlled demand-based scaling test was not documented.

### Proposed Improvement

I plan to introduce metric-based Auto Scaling policies and controlled application workload testing.

The objective is to validate the actual behavior of the infrastructure when application demand changes.

---

### Proposed Scaling Metrics

| Metric | Intended Purpose |
| --- | --- |
| ASGAverageCPUUtilization | Scale According to Compute Utilization |
| ALBRequestCountPerTarget | Scale According to Request Demand |
| TargetResponseTime | Evaluate Application Responsiveness |
| HealthyHostCount | Monitor Application Capacity Availability |
| UnHealthyHostCount | Identify Application Target Failures |
| ECSServiceAverageCPUUtilization | Potential ECS CPU-Based Scaling |
| ECSServiceAverageMemoryUtilization | Potential ECS Memory-Based Scaling |

---

### Proposed Load Testing Tools

- Apache JMeter.
- Locust.
- Grafana k6.

A suitable tool will be selected to generate controlled requests against the authorized SecureTrack test environment.

---

### Proposed Load Testing Workflow

```text
Baseline Infrastructure
          |
          v
Generate Controlled Application Requests
          |
          v
Monitor CPU and Request Activity
          |
          v
Observe Scaling Policy Behavior
          |
          v
Validate Additional Compute Capacity
          |
          v
Evaluate Application Response Times
          |
          v
Reduce Test Workload
          |
          v
Observe Scale-In Behavior
          |
          v
Document Performance Results
```

---

### Proposed Performance Indicators

| Performance Indicator | Validation Objective |
| --- | --- |
| Requests per Second | Measure Application Throughput |
| Average Response Time | Observe Typical Application Latency |
| p95 Response Time | Analyze Higher-Latency Requests |
| p99 Response Time | Analyze Tail Latency |
| HTTP Error Rate | Evaluate Application Reliability |
| CPU Utilization | Observe Compute Demand |
| Memory Utilization | Observe Application Resource Consumption |
| Scale-Out Duration | Measure Additional Capacity Provisioning Time |
| Scale-In Duration | Measure Capacity Reduction Behavior |
| Healthy Target Count | Validate Application Availability During Scaling |
| Database Connections | Observe Persistent Data Layer Demand |

The resulting measurements will provide a more meaningful basis for infrastructure sizing and performance optimization.

No performance targets or benchmark results are claimed before the corresponding tests are executed.

---

## 1️⃣3️⃣ Future Improvement — Enhanced High Availability and Disaster Recovery

### Current Implementation

SecureTrack demonstrates a Multi-AZ network architecture, a Multi-AZ Application Load Balancer, and multiple healthy application instances.

However, complete infrastructure resilience requires additional validation of failure scenarios and supporting infrastructure dependencies.

### Proposed Improvement

The next implementation will introduce controlled resilience and recovery testing.

---

### Proposed Resilience Validation Scenarios

| Failure Scenario | Validation Objective |
| --- | --- |
| Application Process Failure | Verify Application Recovery Behavior |
| Individual EC2 Instance Failure | Verify Traffic Distribution to Remaining Healthy Targets |
| Auto Scaling Instance Termination | Verify Replacement and Capacity Restoration |
| Availability Zone Disruption Simulation | Evaluate Application-Layer Resilience |
| Database Failover | Verify Database Reconnection and Application Recovery |
| Application Deployment Failure | Validate Rollback Mechanisms |
| Credential Rotation | Verify Continued Authorized Database Connectivity |
| Infrastructure Recovery | Validate Reproducibility Through Infrastructure as Code |

These tests should be performed in a controlled non-production environment with appropriate safety controls.

---

### Database Resilience Improvements

The future database architecture will include:

- Verification of the RDS Multi-AZ deployment configuration.
- Automated backup configuration.
- Appropriate database backup retention.
- Database snapshot lifecycle management.
- Point-in-time recovery evaluation.
- Controlled database failover testing.
- Database restoration testing.
- Application database reconnection validation.

---

### Network Resilience Improvements

The initial architecture uses a single NAT Gateway.

Although this reduced the initial infrastructure cost, it introduced a shared outbound connectivity dependency.

A future production-oriented implementation will evaluate:

- Dedicated NAT Gateways across Availability Zones.
- Availability Zone-specific private route tables.
- VPC Interface Endpoints for supported AWS services.
- VPC Gateway Endpoints for Amazon S3 where applicable.
- Reduced dependency on unnecessary public service communication.

The final network architecture will balance resilience requirements against additional infrastructure expenditure.

---

### Recovery Objectives

Future resilience testing should establish and validate appropriate recovery objectives.

| Recovery Metric | Meaning |
| --- | --- |
| Recovery Time Objective (RTO) | Target Duration for Restoring Service |
| Recovery Point Objective (RPO) | Maximum Acceptable Data Loss Expressed as Time |
| Failover Duration | Observed Time Required for Failover |
| Instance Recovery Duration | Time Required to Restore Application Capacity |
| Deployment Rollback Duration | Time Required to Restore a Previous Application Version |

The exact objectives will be determined according to the intended application requirements.

---

## 1️⃣4️⃣ Future Improvement — Advanced Monitoring and Observability

### Current Implementation

The initial SecureTrack monitoring implementation focused on native Amazon CloudWatch metrics for EC2 and the Application Load Balancer.

The metrics analyzed included:

- CPUUtilization.
- RequestCount.
- TargetResponseTime.
- HTTPCode_Target_2XX_Count.

These observations established an initial monitoring baseline.

### Proposed Improvement

Future iterations will introduce a more comprehensive observability architecture combining metrics, logs, traces, dashboards, and automated alerts.

---

### Proposed Observability Components

| Technology | Intended Purpose |
| --- | --- |
| Amazon CloudWatch | Centralized AWS Monitoring |
| CloudWatch Agent | Enhanced Instance Metrics and Log Collection |
| CloudWatch Logs | Centralized Application Logging |
| CloudWatch Dashboards | Operational Visualization |
| CloudWatch Alarms | Proactive Operational Alerting |
| Amazon SNS | Alert Notifications |
| AWS X-Ray | Distributed Application Tracing |
| OpenTelemetry | Standardized Application Telemetry |
| Prometheus | Potential Cloud-Native Metrics Collection |
| Grafana | Advanced Operational Dashboards |

---

### Proposed Observability Architecture

```text
              SecureTrack Infrastructure
                         |
         +---------------+---------------+
         |               |               |
         v               v               v
       Metrics          Logs           Traces
         |               |               |
         +---------------+---------------+
                         |
                         v
              Observability Platform
                         |
           +-------------+-------------+
           |                           |
           v                           v
    Operational Dashboards       Automated Alerts
           |                           |
           +-------------+-------------+
                         |
                         v
                  Incident Detection
                         |
                         v
                Operational Investigation
```

---

### Proposed Monitoring Objectives

- Monitor application availability.
- Monitor application request volume.
- Monitor response time percentiles.
- Monitor application HTTP errors.
- Monitor healthy and unhealthy targets.
- Monitor EC2 or ECS resource utilization.
- Monitor database performance.
- Centralize application logs.
- Introduce structured JSON logging.
- Establish appropriate log retention.
- Configure actionable operational alarms.
- Introduce distributed tracing where useful.
- Correlate infrastructure and application behavior.
- Establish application reliability indicators.

---

### Service Reliability Indicators

Future monitoring could establish measurable Service Level Indicators (SLIs), including:

- Successful application request ratio.
- Application availability.
- Application response time.
- Application error rate.
- Database connectivity availability.
- Infrastructure recovery behavior.

Appropriate Service Level Objectives (SLOs) will be defined after establishing reliable performance and availability baselines.

---

## 1️⃣5️⃣ Future Improvement — DevSecOps and Automated Security Validation

### Security Evolution

The initial SecureTrack implementation established several foundational security controls, including private network placement, Security Groups, IAM, IMDSv2, AWS Systems Manager, and centralized credential storage.

The next evolution will integrate security validation directly into the infrastructure and application delivery lifecycle.

Rather than treating security as a separate final deployment activity, I plan to introduce security checks throughout development, infrastructure provisioning, application packaging, and deployment.

---

### Proposed DevSecOps Toolchain

| Security Area | Proposed Technology |
| --- | --- |
| Infrastructure as Code Security | Checkov / Trivy |
| Terraform Quality Analysis | TFLint |
| Python Security Analysis | Bandit |
| Dependency Vulnerability Scanning | pip-audit |
| Container Vulnerability Scanning | Trivy / Amazon Inspector |
| Secret Detection | Gitleaks |
| Software Supply Chain Visibility | SBOM Generation |
| AWS Activity Auditing | AWS CloudTrail |
| Threat Detection | Amazon GuardDuty |
| Security Findings Management | AWS Security Hub |
| Web Application Protection | AWS WAF |
| Configuration Compliance | AWS Config |

The final toolchain will be selected according to the project's security requirements and operational complexity.

---

### Proposed Secure CI/CD Workflow

```text
Application and Infrastructure Code
                  |
                  v
         GitHub Pull Request
                  |
                  v
          Automated Validation
                  |
        +---------+---------+
        |         |         |
        v         v         v
      Tests    Security   IaC Scanning
        |         |         |
        +---------+---------+
                  |
                  v
           Policy Evaluation
                  |
          +-------+-------+
          |               |
          v               v
       Approved         Rejected
          |               |
          v               v
      Deployment     Correct Findings
```

---

### Additional Application Security Objectives

Because SecureTrack is designed as a cybersecurity incident tracking application, application-level security will also be a priority.

Future improvements will include:

- User authentication.
- Role-based access control.
- Secure password management.
- Secure session configuration.
- CSRF protection.
- Input validation.
- Secure HTTP response headers.
- Application audit logging.
- Appropriate API authorization.
- Protection against common web application vulnerabilities.

These improvements will complement the existing infrastructure security architecture.

---

### Proposed AWS WAF Integration

```text
Internet Users
      |
      v
Application Load Balancer
      |
      +--- AWS WAF Web ACL
      |
      v
Authorized Application Traffic
      |
      v
Private SecureTrack Application
```

AWS WAF could be associated with the Application Load Balancer to introduce application-layer request filtering.

Potential capabilities include:

- Managed web application protection rules.
- Rate-based request controls.
- Request inspection.
- IP-based access restrictions where appropriate.
- Monitoring of blocked application requests.

Security rules should be evaluated and tested to avoid unintentionally blocking legitimate application traffic.

---

## 1️⃣6️⃣ Future Improvement — Cybersecurity Service API Integration

### Application Evolution

The initial SecureTrack dashboard demonstrates cybersecurity incident categorization using source labels such as:

- AWS Security Hub.
- Amazon GuardDuty.
- Amazon CloudWatch.
- AWS WAF.

These labels were used to represent demonstration incident sources.

They do not independently establish automated integration with the corresponding AWS service APIs.

### Proposed Improvement

A future application iteration will introduce automated cybersecurity event ingestion.

The objective is to evolve SecureTrack from a manually populated incident tracking application into a platform capable of receiving and managing selected AWS security findings and operational events.

---

### Proposed API and Event Integration Architecture

```text
AWS Security Hub -----+
                      |
Amazon GuardDuty -----+
                      |
CloudWatch Events ----+----> Amazon EventBridge
                      |              |
AWS WAF Events -------+              v
                             AWS Lambda Function
                                     |
                                     v
                             SecureTrack Ingestion API
                                     |
                                     v
                              Amazon RDS PostgreSQL
                                     |
                                     v
                              SecureTrack Dashboard
```

Event sources and routing mechanisms will be configured according to the actual event formats and integration capabilities of each AWS service.

---

### Proposed Integration Objectives

- Retrieve authorized AWS security findings.
- Process selected security events.
- Normalize event information.
- Classify incident severity.
- Identify the originating security service.
- Deduplicate repeated findings.
- Create or update incident records.
- Maintain incident investigation status.
- Establish secure API authentication.
- Implement retry and failure handling.
- Maintain application audit logs.

The implementation could use Boto3, Amazon EventBridge, AWS Lambda, and REST API endpoints.

---

### Expected Engineering Benefits

- Reduced manual incident entry.
- Improved security event visibility.
- Centralized incident tracking.
- Practical AWS SDK and API integration.
- Event-driven application architecture experience.
- Stronger integration between Cloud Engineering and cybersecurity operations.

---

## 1️⃣7️⃣ Future Improvement — Advanced FinOps and Cost Optimization

### Current Implementation

The initial SecureTrack project included AWS Cost Anomaly Detection analysis and identification of persistent infrastructure expenditure risks.

The original project financial analysis identified Amazon EBS as the largest contributor to the reported anomaly impact.

This reinforced the importance of reviewing compute, storage, networking, database, and credential management resources throughout their lifecycle.

### Proposed Improvement

Future SecureTrack iterations will introduce a more structured cloud financial management strategy.

---

### Proposed FinOps Components

| Financial Management Area | Proposed Implementation |
| --- | --- |
| Budget Monitoring | AWS Budgets |
| Unexpected Expenditure | AWS Cost Anomaly Detection |
| Cost Allocation | Resource Tags and Cost Allocation Tags |
| Cost Analysis | AWS Cost Explorer |
| Infrastructure Rightsizing | CloudWatch Metrics and AWS Compute Optimizer |
| Storage Lifecycle | Automated Volume and Snapshot Review |
| Environment Scheduling | Controlled Non-Production Resource Scheduling |
| Infrastructure Cleanup | Terraform-Based Resource Destruction |
| Container Image Retention | Amazon ECR Lifecycle Policies |
| Monitoring Cost Management | CloudWatch Log Retention Policies |

---

### Proposed Resource Tagging Strategy

| Tag Key | Example Value |
| --- | --- |
| Project | SecureTrack |
| Environment | Development |
| ManagedBy | Terraform |
| Application | SecureTrack |
| Component | Compute |
| CostCenter | CloudEngineering |
| Owner | PlatformEngineering |

Resource tags will support infrastructure identification, financial reporting, automated management, and environment separation.

Cost allocation tags will be activated where required for AWS billing reports.

---

### Proposed Cost Optimization Objectives

- Evaluate application compute rightsizing.
- Evaluate database instance rightsizing.
- Review persistent EBS storage consumption.
- Remove obsolete snapshots and AMIs.
- Evaluate NAT Gateway expenditure.
- Evaluate appropriate VPC endpoint usage.
- Optimize container resource allocation.
- Establish development environment schedules.
- Configure appropriate monitoring retention.
- Introduce financial alerts.
- Compare alternative infrastructure architectures.
- Automate temporary environment cleanup.

Actual financial improvements will be measured using comparable infrastructure configurations, workload assumptions, and observation periods.

---

### Proposed Automated Environment Lifecycle

```text
Infrastructure Required
          |
          v
Terraform Deployment
          |
          v
Application Validation
          |
          v
Development or Testing
          |
          v
Monitoring and Cost Analysis
          |
          v
Preserve Required Data
          |
          v
Approved Infrastructure Destruction
          |
          v
Verify Remaining Billable Resources
```

This approach will reduce the risk of leaving unnecessary demonstration infrastructure provisioned indefinitely.

---

## 1️⃣8️⃣ Future Improvement — Automated Testing and Deployment Validation

### Current Implementation

The initial SecureTrack infrastructure was validated through AWS Management Console observations, application terminal output, database connectivity tests, Target Group health checks, and successful browser access.

Although these validation methods demonstrated functional infrastructure behavior, the next iteration will introduce more repeatable automated testing.

### Proposed Testing Strategy

| Testing Category | Validation Objective |
| --- | --- |
| Unit Testing | Validate Individual Application Components |
| Integration Testing | Validate Application-to-Database Communication |
| API Testing | Validate Application API Behavior |
| Smoke Testing | Confirm Essential Application Functionality After Deployment |
| Infrastructure Testing | Validate Provisioned Infrastructure Configuration |
| Security Testing | Identify Application and Infrastructure Security Risks |
| Load Testing | Evaluate Application Performance Under Controlled Demand |
| Resilience Testing | Evaluate Infrastructure Recovery Behavior |
| Regression Testing | Prevent Previously Resolved Issues from Returning |
| Deployment Testing | Validate Successful Application Releases |

---

### Proposed Testing Technologies

- Pytest.
- Python requests.
- Terraform validation and tests.
- TFLint.
- Checkov.
- Trivy.
- Locust or k6.
- GitHub Actions.

---

### Proposed Quality Gates

A deployment should progress only after satisfying the required validation criteria.

These criteria may include:

- Successful application unit tests.
- Successful database integration tests.
- Successful infrastructure configuration validation.
- No unresolved critical security findings according to project policy.
- Successful application build.
- Successful infrastructure provisioning.
- Successful application health checks.
- Successful post-deployment smoke tests.

This approach will introduce a more structured and reliable application delivery lifecycle.

---

# 🏗️ Target Automated Infrastructure Architecture

The long-term SecureTrack architecture combines infrastructure automation, secure application delivery, containerized workloads, centralized persistence, observability, and financial governance.

```text
                          DEVELOPER
                              |
                              v
                       GITHUB REPOSITORY
                              |
                              v
                        GITHUB ACTIONS
                              |
              +---------------+---------------+
              |                               |
              v                               v
      TERRAFORM PIPELINE                APPLICATION PIPELINE
              |                               |
              v                               v
   Infrastructure Validation              Unit Testing
              |                               |
              v                               v
       Security Scanning               Security Scanning
              |                               |
              v                               v
       Terraform Plan                    Docker Build
              |                               |
              v                               v
      Deployment Approval                Amazon ECR
              |                               |
              +---------------+---------------+
                              |
                              v
                   AUTOMATED AWS ENVIRONMENT
                              |
                       Amazon Route 53
                              |
                              v
                   Application Load Balancer
                       HTTPS + ACM + WAF
                              |
               +--------------+--------------+
               |                             |
               v                             v
       Private ECS Tasks A           Private ECS Tasks B
               |                             |
               +--------------+--------------+
                              |
                              v
                  Amazon RDS PostgreSQL
                              |
               +--------------+--------------+
               |              |              |
               v              v              v
        Secrets Manager   CloudWatch    AWS Security
                          Monitoring      Services
                              |
                              v
                    Operational Alerting
                              |
                              v
                     Financial Monitoring
```

This architecture represents the proposed containerized and automated evolution of SecureTrack.

The manually deployed EC2-based architecture will remain an important reference implementation for understanding AWS infrastructure fundamentals.

---

# 📋 Implementation Priority Matrix

| Improvement | Priority | Target Version |
| --- | --- | --- |
| Production Application Runtime and Debug Mode Removal | Critical | V2 |
| Centralized PostgreSQL Persistence | Critical | V2 |
| Secure Runtime Credential Management | Critical | V2 |
| Terraform Infrastructure as Code | Critical | V2 |
| HTTPS and ACM Integration | High | V2 |
| RDS Availability and Backup Validation | High | V2 |
| CloudWatch Alarms and Centralized Logging | High | V2 |
| AWS Budgets and Cost Allocation | High | V2 |
| GitHub Actions CI/CD | High | V3 |
| Automated Application Testing | High | V3 |
| Automated Security Scanning | High | V3 |
| Automated AMI Creation | Medium | V3 |
| Controlled Load Testing | High | V3 |
| Infrastructure Resilience Testing | High | V3 |
| Docker Containerization | High | V4 |
| Amazon ECR Integration | High | V4 |
| Amazon ECS Fargate | High | V4 |
| AWS WAF Integration | Medium | V3 / V4 |
| Cybersecurity Event API Integration | Medium | V4 |
| Advanced Distributed Tracing | Medium | V4 |
| Kubernetes and Amazon EKS | Exploratory | V5 |
| GitOps with Argo CD | Exploratory | V5 |

The priority matrix is based on architectural dependencies, security requirements, operational value, and the progressive evolution of the project.

The implementation order may be adjusted according to technical requirements, available resources, and financial constraints.

---

# ✅ Future Implementation Checklist

## SecureTrack V1 — Manual AWS Infrastructure

- [x] AWS 3-tier architecture design.
- [x] Multi-AZ network infrastructure.
- [x] Public and private subnet segmentation.
- [x] Security Group configuration.
- [x] IAM role configuration.
- [x] AWS Systems Manager Session Manager.
- [x] AWS Secrets Manager credential storage.
- [x] Amazon RDS PostgreSQL deployment.
- [x] PostgreSQL connectivity validation.
- [x] Private EC2 application deployment.
- [x] Application Load Balancer.
- [x] Application health check troubleshooting.
- [x] Custom Amazon Machine Image.
- [x] EC2 Launch Template.
- [x] EC2 Auto Scaling Group.
- [x] Multi-instance application health validation.
- [x] Amazon CloudWatch metrics analysis.
- [x] AWS Cost Anomaly Detection analysis.
- [x] Infrastructure documentation.

## SecureTrack V2 — Infrastructure as Code

- [ ] Implement reusable Terraform modules.
- [ ] Configure Terraform remote state.
- [ ] Introduce environment-specific infrastructure.
- [ ] Rebuild the AWS infrastructure using Terraform.
- [ ] Configure production-grade application serving.
- [ ] Disable Flask debug mode.
- [ ] Implement centralized PostgreSQL persistence.
- [ ] Implement secure runtime secret retrieval.
- [ ] Implement HTTPS using AWS Certificate Manager.
- [ ] Configure custom DNS using Amazon Route 53.
- [ ] Introduce CloudWatch alarms.
- [ ] Establish centralized application logging.
- [ ] Verify RDS Multi-AZ configuration.
- [ ] Establish database backup and recovery validation.
- [ ] Introduce AWS Budgets and cost allocation.
- [ ] Validate repeatable infrastructure deployment and destruction.

## SecureTrack V3 — CI/CD and DevSecOps

- [ ] Create GitHub Actions workflows.
- [ ] Configure GitHub Actions OIDC authentication with AWS.
- [ ] Automate Terraform validation.
- [ ] Automate application testing.
- [ ] Introduce infrastructure security scanning.
- [ ] Introduce Python dependency security scanning.
- [ ] Automate secret detection.
- [ ] Automate application deployment.
- [ ] Evaluate automated AMI creation.
- [ ] Implement deployment rollback procedures.
- [ ] Implement metric-based Auto Scaling policies.
- [ ] Perform controlled application load testing.
- [ ] Perform controlled infrastructure resilience testing.

## SecureTrack V4 — Containerized AWS Architecture

- [ ] Create a Dockerfile.
- [ ] Introduce Docker Compose for local development.
- [ ] Build and validate the SecureTrack container image.
- [ ] Scan container images for vulnerabilities.
- [ ] Configure Amazon ECR.
- [ ] Automate container image publishing.
- [ ] Deploy the application using Amazon ECS Fargate.
- [ ] Configure ECS task and execution roles.
- [ ] Configure ECS Service Auto Scaling.
- [ ] Integrate ECS with the Application Load Balancer.
- [ ] Configure centralized container logging.
- [ ] Implement automated container deployments.
- [ ] Evaluate AWS WAF integration.
- [ ] Implement cybersecurity event API integration.
- [ ] Introduce advanced application observability.

## SecureTrack V5 — Advanced Cloud-Native Architecture

- [ ] Evaluate Amazon EKS architecture.
- [ ] Deploy SecureTrack using Kubernetes.
- [ ] Configure Kubernetes Deployments and Services.
- [ ] Introduce Helm application packaging.
- [ ] Evaluate Kubernetes network security.
- [ ] Configure Kubernetes application scaling.
- [ ] Introduce Prometheus and Grafana.
- [ ] Evaluate GitOps using Argo CD.
- [ ] Compare Kubernetes and ECS operational complexity.
- [ ] Compare infrastructure costs and workload suitability.

---

# 🎯 Expected Long-Term Engineering Outcomes

The continuous evolution of SecureTrack aims to establish a comprehensive cloud engineering and DevOps implementation covering the complete infrastructure and application lifecycle.

The expected long-term capabilities include:

- Reproducible AWS infrastructure provisioning.
- Modular Infrastructure as Code.
- Secure infrastructure configuration.
- Automated application validation.
- Automated application deployment.
- Consistent runtime environments.
- Containerized application delivery.
- Centralized persistent data management.
- Secure runtime credential retrieval.
- Encrypted application communication.
- Automated infrastructure capacity management.
- Validated application resilience.
- Advanced operational monitoring.
- Centralized security visibility.
- Event-driven cybersecurity integration.
- Automated infrastructure lifecycle management.
- Measurable cloud financial optimization.
- Comprehensive engineering documentation.

---

# 🌱 Continuous Engineering Philosophy

SecureTrack was intentionally developed progressively.

I began with manual infrastructure provisioning to understand the responsibilities and dependencies of individual AWS services before introducing more advanced automation technologies.

This approach allowed me to build a practical understanding of the infrastructure rather than treating Infrastructure as Code or CI/CD as isolated tools.

My objective is to ensure that every future automation capability is supported by a clear understanding of the architecture it manages.

The evolution of SecureTrack follows a continuous engineering philosophy:

```text
UNDERSTAND
     |
     v
DESIGN
     |
     v
IMPLEMENT
     |
     v
VALIDATE
     |
     v
TROUBLESHOOT
     |
     v
STANDARDIZE
     |
     v
AUTOMATE
     |
     v
SECURE
     |
     v
MONITOR
     |
     v
OPTIMIZE
     |
     v
CONTINUOUSLY IMPROVE
```

Every iteration will build upon the technical lessons, architectural decisions, operational observations, and implementation experience acquired during the previous version.

SecureTrack is therefore not simply a completed AWS infrastructure project.

It represents an evolving cloud engineering initiative through which I continue to explore AWS architecture, Infrastructure as Code, DevOps, DevSecOps, container orchestration, observability, reliability engineering, and cloud financial management.

---


# 🏁 Final Conclusion

## From Architectural Vision to Practical Cloud Engineering

SecureTrack represents much more than the deployment of a Python application on Amazon Web Services.

It represents a complete cloud engineering journey, beginning with an architectural concept and progressing through infrastructure design, network configuration, security implementation, database deployment, application delivery, troubleshooting, scalability, operational monitoring, and cloud financial management.

Throughout this project, my objective was not simply to provision individual AWS resources, but to understand how these services interact within a complete infrastructure ecosystem.

Every architectural decision was made with consideration for security, availability, scalability, maintainability, operational complexity, and financial impact.

The project allowed me to transform theoretical cloud architecture concepts into a practical AWS infrastructure implementation supported by technical evidence and comprehensive documentation.

---

## 🏆 What I Successfully Achieved

Through the initial implementation of SecureTrack, I successfully designed and deployed an AWS 3-tier application infrastructure incorporating:

- A dedicated Virtual Private Cloud distributed across two Availability Zones.
- Six public and private subnets with dedicated routing configurations.
- Controlled outbound Internet connectivity through a NAT Gateway.
- Dedicated Security Groups for infrastructure communication.
- IAM role-based infrastructure access.
- Secure remote administration through AWS Systems Manager Session Manager.
- IMDSv2 enforcement on the initial application instance.
- Centralized database credential storage using AWS Secrets Manager.
- Managed PostgreSQL database infrastructure using Amazon RDS.
- Private EC2 application servers running a Python/Flask application.
- An internet-facing Application Load Balancer.
- Application-level health checks.
- A reusable custom Amazon Machine Image.
- A standardized EC2 Launch Template.
- An operational EC2 Auto Scaling Group.
- Multi-AZ application compute redundancy.
- Infrastructure monitoring using Amazon CloudWatch.
- Financial analysis using AWS Cost Anomaly Detection.

These components were implemented progressively, with each phase establishing the technical foundation required for the following stage.

---

## 📊 Final Project Results

| Engineering Indicator | Final Result |
| --- | --- |
| Architecture | AWS 3-Tier Architecture |
| AWS Region | us-east-1 |
| Availability Zones | 2 |
| Dedicated Subnets | 6 |
| Dedicated Route Tables | 3 |
| Security Groups | 3 |
| Managed Database | Amazon RDS PostgreSQL |
| Database Connectivity | Successfully Validated |
| Observed Database Connection Encryption | TLS 1.2 |
| Secure Remote Administration | AWS Systems Manager |
| Application Deployment | Successfully Validated |
| Public Application Delivery | Application Load Balancer |
| Initial Healthy Targets | 0 of 1 |
| Healthy Targets After Troubleshooting | 1 of 1 |
| Final Healthy Targets | 3 of 3 |
| Final Unhealthy Targets | 0 |
| Healthy Target Ratio at Validation | 100% |
| Auto Scaling Capacity Range | 2–4 Managed Instances |
| CloudWatch Metrics Analyzed | 4 |
| Reported Cost Anomalies Analyzed | 4 |
| Documented Implementation Phases | 8 |
| Supporting Infrastructure Screenshots | 36 |

These results demonstrate the successful implementation of the primary SecureTrack infrastructure objectives.

The observed results reflect the deployment validation environment and should not be interpreted as production-scale performance benchmarks or guaranteed availability commitments.

---

## 💡 Beyond Infrastructure Provisioning

One of the most valuable aspects of SecureTrack was understanding that successful cloud engineering requires more than familiarity with AWS services.

Creating an EC2 instance, configuring a database, or deploying a Load Balancer represents only part of the engineering process.

The real challenge is ensuring that these components operate together consistently and securely.

Throughout SecureTrack, I developed a deeper practical understanding of the relationships between:

- Infrastructure architecture and application requirements.
- Network connectivity and security boundaries.
- Identity management and operational access.
- Application runtime configuration and infrastructure availability.
- Compute capacity and application scalability.
- Database connectivity and persistent application state.
- Infrastructure monitoring and operational troubleshooting.
- Architectural decisions and financial consequences.

This experience reinforced the importance of approaching cloud infrastructure as an integrated system rather than a collection of independently configured services.

---

## 🛠️ Problem-Solving as a Core Engineering Skill

The SecureTrack implementation was not without challenges.

One of the most significant issues encountered during the project involved Application Load Balancer health check failures.

Although the underlying EC2 instance was running, the application target was initially classified as unhealthy.

Resolving this issue required investigating the complete communication path between the Load Balancer and the application server, including application execution, network binding, listening ports, Security Group rules, and application responses.

The successful recovery of the application target, followed by the validation of three healthy targets during the Auto Scaling phase, demonstrated the importance of structured infrastructure troubleshooting.

The experience reinforced an important engineering principle:

> A successfully provisioned infrastructure resource is not necessarily a successfully functioning application.

This distinction has become a fundamental part of my approach to cloud infrastructure engineering.

Rather than relying exclusively on resource status indicators, I prioritize functional validation, dependency analysis, technical evidence, and measurable operational results.

---

## 🔐 Security as an Architectural Responsibility

Security was considered from the initial architecture design rather than being introduced exclusively after application deployment.

Throughout SecureTrack, I implemented security controls covering network segmentation, restricted infrastructure communication, identity-based administration, instance metadata protection, centralized credential storage, and encrypted database connectivity.

The project reinforced that cloud security is not achieved through a single AWS service or configuration.

It requires multiple complementary controls working together across the infrastructure lifecycle.

At the same time, the implementation helped identify additional production hardening requirements, including HTTPS, secure runtime secret retrieval, application authentication, production-grade application serving, and automated security validation.

Recognizing these remaining requirements is an important part of responsible cloud architecture and DevSecOps engineering.

---

## ⚙️ From Manual Infrastructure to DevOps Automation

The initial version of SecureTrack was intentionally implemented manually using the AWS Management Console.

This decision allowed me to understand the purpose, configuration requirements, responsibilities, and dependencies of each infrastructure component before introducing Infrastructure as Code.

Rather than immediately automating infrastructure that I had not independently validated, I focused first on understanding how the architecture operates.

This approach established a practical foundation for the next evolution of SecureTrack.

Future versions will progressively introduce:

- Terraform-based Infrastructure as Code.
- GitHub Actions CI/CD pipelines.
- Automated infrastructure validation.
- Automated application testing.
- Secure deployment authentication.
- Docker containerization.
- Amazon ECR container image management.
- Amazon ECS Fargate deployment.
- Advanced DevSecOps practices.
- Enhanced monitoring and observability.
- Automated infrastructure lifecycle management.
- Potential Kubernetes-based architecture exploration.

My objective is not simply to automate infrastructure provisioning.

It is to build infrastructure automation based on a clear understanding of the architecture, its dependencies, its security requirements, and its operational behavior.

---

## 💰 Understanding the Financial Responsibility of Cloud Engineering

SecureTrack also reinforced the importance of cloud financial management.

Technical functionality alone does not determine whether an architecture is appropriate.

Infrastructure expenditure, resource utilization, storage retention, network services, database sizing, and lifecycle management must also be considered.

Through AWS Cost Anomaly Detection, I investigated unexpected expenditure and identified Amazon EBS as the largest contributor to the reported anomaly impact.

This experience demonstrated that cloud resources can continue generating charges independently of active application usage.

It also reinforced the importance of balancing infrastructure resilience, performance, security, scalability, and financial sustainability.

Cost awareness is therefore an essential component of my cloud engineering approach rather than a separate administrative responsibility.

---

## 🎓 Professional and Technical Growth

The implementation of SecureTrack strengthened my practical capabilities across multiple engineering disciplines:

- AWS Cloud Architecture.
- Cloud Infrastructure Engineering.
- Cloud Networking.
- Infrastructure Security.
- Linux Systems Administration.
- Python Application Deployment.
- Managed Database Integration.
- Application Load Balancing.
- Infrastructure Automation.
- High Availability Architecture.
- Horizontal Scalability.
- Infrastructure Troubleshooting.
- Cloud Operations.
- Observability.
- FinOps.
- Technical Documentation.

More importantly, the project strengthened my ability to connect these disciplines within a single architectural and operational framework.

It reinforced my understanding that effective cloud engineering requires technical knowledge, structured reasoning, practical validation, continuous learning, and responsible decision-making.

SecureTrack provides practical evidence of my ability to approach complex infrastructure requirements from both architectural and operational perspectives.

---

## 📌 Project Status and Engineering Transparency

The initial manual implementation of SecureTrack has been completed and documented.

The project successfully demonstrates a functional AWS application delivery environment, private infrastructure administration, managed database connectivity, automated compute provisioning, Multi-AZ application deployment, operational monitoring, and cloud cost analysis.

However, the current implementation should be considered a functional cloud engineering reference architecture rather than a fully certified production-ready platform.

Additional implementation and validation remain necessary in the following areas:

- Production-grade application runtime configuration.
- HTTPS application delivery.
- Automated runtime credential retrieval.
- Consistent PostgreSQL persistence across all application instances.
- RDS Multi-AZ deployment verification and database failover testing.
- Demand-based Auto Scaling validation.
- Controlled infrastructure resilience testing.
- Automated security validation.
- Centralized logging and proactive alerting.
- Terraform infrastructure automation.
- CI/CD implementation.

These requirements are documented in the project's future development roadmap.

Maintaining transparency about completed implementations, validated results, architectural limitations, and planned improvements is an important part of my professional engineering philosophy.

---

## 🌍 My Cloud Engineering Philosophy

Throughout SecureTrack, I followed a progressive engineering approach:

```text
          UNDERSTAND
               |
               v
             DESIGN
               |
               v
           IMPLEMENT
               |
               v
            SECURE
               |
               v
            VALIDATE
               |
               v
          TROUBLESHOOT
               |
               v
             SCALE
               |
               v
            MONITOR
               |
               v
            OPTIMIZE
               |
               v
           DOCUMENT
               |
               v
           AUTOMATE
               |
               v
      CONTINUOUSLY IMPROVE
```

This approach reflects my belief that infrastructure automation should be built upon a strong understanding of infrastructure fundamentals.

Every architecture should be designed with a clear purpose.

Every implementation should be validated.

Every technical failure should provide an opportunity to improve.

Every security decision should be intentional.

Every resource should provide measurable or operational value.

Every successful implementation should establish a foundation for future improvement.

---

## 🚀 Final Statement

SecureTrack represents a significant milestone in my journey as a Cloud Architect and DevOps Engineer.

It demonstrates my ability to design and implement interconnected AWS infrastructure, establish security controls, deploy applications, investigate technical failures, introduce scalable compute infrastructure, monitor operational behavior, and evaluate cloud expenditure.

From the initial architectural diagram to the successful validation of multiple healthy application targets, every phase contributed to a deeper understanding of practical cloud engineering.

The completion of this manual implementation does not represent the end of SecureTrack.

Instead, it establishes the foundation for its evolution into a more automated, secure, reproducible, observable, and production-oriented cloud infrastructure.

My next objective is to transform this architecture through Infrastructure as Code, CI/CD automation, containerization, advanced security practices, and continuous operational improvement.

SecureTrack reflects my commitment to building cloud infrastructure that is not only functional, but also thoughtfully designed, systematically validated, professionally documented, and capable of continuous evolution.

> My objective is not simply to deploy cloud infrastructure, but to engineer secure, resilient, scalable, maintainable, and cost-conscious systems that deliver meaningful value.

**SecureTrack — Designed with purpose. Engineered with security. Validated through practice. Built for continuous evolution.**

---


# 👨‍💻 Author & Contact

## Dassaev Tchouta Diepa

**Cloud Architect | AWS Cloud Engineer | DevOps Engineer**

Passionate about designing, deploying, securing, and automating scalable cloud infrastructure, I am an IT professional with over eight years of experience across IT Support, Systems Administration, Cloud Engineering, and Cloud Architecture.

My professional interests focus on building secure, resilient, scalable, and cost-efficient infrastructure solutions through modern cloud technologies, Infrastructure as Code, DevOps practices, and continuous improvement.

I particularly enjoy solving complex infrastructure challenges, automating repetitive operational processes, and transforming architectural requirements into practical technical solutions.

---

## 🎓 Education

| Degree | Institution |
| --- | --- |
| Master of Science in Information Technology | University of the People - USA |
| Bachelor of Science in Computer Science | University of Yaounde I - Cameroon |

- Master's Degree completed in January 2026.
- Final Master's CGPA: **3.95 / 4.00**

My academic background combines analytical reasoning, scientific problem-solving, information technology, and practical infrastructure engineering.

---

## 💼 Professional Areas of Expertise

### Cloud Computing & Architecture

- Amazon Web Services (AWS)
- Cloud Solutions Architecture
- Cloud Infrastructure Engineering
- Multi-AZ Architecture
- High Availability and Fault Tolerance
- Cloud Networking
- Cloud Security
- Infrastructure Scalability
- Cloud Cost Optimization

### DevOps & Infrastructure Automation

- Terraform
- AWS CloudFormation
- Docker
- Kubernetes
- Amazon ECS and EKS
- GitHub Actions
- Jenkins
- CI/CD Pipelines
- Infrastructure as Code
- Python
- Bash
- PowerShell
- Git and GitHub

### Systems & Network Administration

- Linux Server Administration
- Windows Server Administration
- Active Directory
- Microsoft Entra ID
- Microsoft 365
- VMware
- Hyper-V
- TCP/IP Networking
- DNS and DHCP
- VPN and Firewall Technologies
- Backup and Disaster Recovery

### Security & Cloud Operations

- AWS Identity and Access Management
- AWS Secrets Manager
- AWS Systems Manager
- Infrastructure Security
- DevSecOps
- Amazon CloudWatch
- Infrastructure Monitoring
- Incident Management
- Infrastructure Troubleshooting
- FinOps and Resource Lifecycle Management

---

## 🌍 Languages

| Language | Proficiency |
| --- | --- |
| French | Native |
| English | Fluent |

---

## 🎯 Professional Interests

I am particularly interested in opportunities involving:

- Cloud Architecture.
- AWS Cloud Engineering.
- DevOps Engineering.
- DevSecOps Engineering.
- Cloud Infrastructure Automation.
- Platform Engineering.
- Cloud Security.
- Site Reliability Engineering.
- Cloud Infrastructure and Operations.

I welcome opportunities to collaborate on challenging infrastructure projects, contribute to innovative engineering teams, and develop reliable cloud solutions that deliver meaningful business value.

---

## 📫 Connect With Me

- **GitHub:** [github.com/tchoutadassaev3-cloud](https://github.com/tchoutadassaev3-cloud)
- **LinkedIn:** [Connect with me on LinkedIn](www.linkedin.com/in/dassaev-tchouta)
- **Email:** YOUR_PROFESSIONAL_EMAIL
- **Location:** Yaoundé, Cameroon
- **Availability:** Open to international professional opportunities, remote collaboration, and relocation.

---

## 📂 Explore My Cloud Engineering Portfolio

### SecureTrack — AWS 3-Tier Architecture

A comprehensive AWS infrastructure implementation demonstrating cloud architecture, network segmentation, private application deployment, security, managed database connectivity, Load Balancing, Auto Scaling, monitoring, and cloud financial management.

[Explore SecureTrack Repository](https://github.com/tchoutadassaev3-cloud/securetrack-aws-3tier)

### End-to-End AWS Static Website Deployment

An AWS static website infrastructure project demonstrating cloud storage, content delivery, custom domain integration, and secure web application delivery.

Technologies include Amazon S3, Amazon CloudFront, AWS Certificate Manager, and DNS configuration.

[Explore My GitHub Projects](https://github.com/tchoutadassaev3-cloud?tab=repositories)

---

## 🤝 Open to Collaboration

I am always interested in exchanging technical knowledge, collaborating on cloud infrastructure projects, exploring new technologies, and contributing to engineering initiatives involving AWS, Infrastructure as Code, DevOps, DevSecOps, and cloud-native architectures.

If you are a recruiter, engineering manager, cloud professional, or developer interested in discussing professional opportunities or technical collaboration, feel free to connect with me.

---

## ⭐ Support This Project

If you find SecureTrack useful or appreciate the technical documentation:

- Give this repository a star.
- Explore the architecture and implementation documentation.
- Share constructive technical feedback.
- Connect with me on GitHub or LinkedIn.
- Follow the future evolution of SecureTrack.

Continuous learning, practical experimentation, and knowledge sharing are fundamental to my engineering philosophy.

---

<div align="center">

# SecureTrack

### AWS 3-Tier Architecture

**Secure • Resilient • Scalable • Observable • Cost-Conscious**

Designed, implemented, validated, and documented by

**Dassaev Tchouta Diepa**

*Cloud Architect | AWS Cloud Engineer | DevOps Engineer*

[![GitHub](https://img.shields.io/badge/GitHub-Follow%20Me-181717?style=for-the-badge&logo=github)](https://github.com/tchoutadassaev3-cloud)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect%20With%20Me-0077B5?style=for-the-badge&logo=linkedin)](YOUR_LINKEDIN_URL)

[![AWS](https://img.shields.io/badge/AWS-Cloud%20Architecture-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)](https://aws.amazon.com/)

---

**Design with purpose. Build with security. Automate with confidence. Engineer for resilience.**

*Thank you for exploring SecureTrack.*

© 2026 Dassaev Tchouta Diepa.

</div>

