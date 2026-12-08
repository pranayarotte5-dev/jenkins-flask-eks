# 🚀 End-to-End CI/CD Pipeline using Jenkins, Docker, AWS ECR and Amazon EKS

![AWS](https://img.shields.io/badge/Cloud-AWS-orange)
![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-red)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![Kubernetes](https://img.shields.io/badge/Orchestration-Kubernetes-blue)
![Python](https://img.shields.io/badge/Language-Python-yellow)

## 📌 Project Overview

This project demonstrates an end-to-end CI/CD pipeline for a Python Flask application using Jenkins, Docker, Amazon ECR and Amazon EKS.

The objective was to automate the complete application delivery process, starting from source code management in GitHub to application deployment on Kubernetes.

Jenkins automates code checkout, dependency installation, unit testing, Docker image creation, image publishing to Amazon ECR and application deployment to Amazon EKS.

The project also demonstrates Kubernetes rolling updates and rollback.

## 🏗️ Architecture

```text
                 Developer
                  MacBook
                     |
                     | Application Development
                     | Unit Tests
                     |
                     v
                  GitHub
                (Main Branch)
                     |
                     | Source Code Checkout
                     v
              Jenkins (AWS EC2)
                     |
             +-------+-------+
             |               |
             v               v
       Install Python     Execute Pytest
       Dependencies       Unit Tests
             |               |
             +-------+-------+
                     |
                     v
                Docker Build
                     |
                     v
                Amazon ECR
              (Docker Images)
                     |
                     v
               Amazon EKS
                     |
              Kubernetes Deployment
                     |
               +-----+-----+
               |           |
             Pod 1       Pod 2
               |           |
               +-----+-----+
                     |
               Flask Application
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| Pytest | Unit testing |
| Git | Version control |
| GitHub | Source code repository |
| Jenkins | CI/CD automation |
| Docker | Containerization |
| Amazon EC2 | Jenkins server |
| Amazon ECR | Docker image registry |
| Amazon EKS | Kubernetes cluster |
| Kubernetes | Container orchestration |
| AWS IAM | Authentication and authorization |
| kubectl | Kubernetes cluster management |
| eksctl | EKS cluster provisioning |

## ☁️ AWS Environment

| Configuration | Value |
|---|---|
| AWS Region | us-east-1 |
| ECR Repository | flask-eks-app |
| EKS Cluster | jenkins-eks-lab |
| EKS Node Group | lab-workers |
| Node Instance Type | t3.medium |
| Kubernetes Namespace | default |
| Application Name | flask-app |
| Application Port | 5001 |
| Jenkins Job | flask-eks-cicd |

Jenkins was installed on an Ubuntu EC2 instance.

An IAM instance role was attached to the Jenkins EC2 instance to provide AWS access without storing long-lived AWS access keys in Jenkins.

## 📂 Project Structure

```text
jenkins-flask-eks/
│
├── app.py
├── requirements.txt
├── test_app.py
├── Dockerfile
├── .dockerignore
├── Jenkinsfile
│
└── k8s/
    ├── deployment.yaml
    └── service
