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
    └── service.yaml
```

## 1️⃣ Flask Application Development

Created a Python Flask application with two endpoints:

- `/` – Returns application information.
- `/health` – Returns application health status.

### app.py

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to my Flask DevOps project!",
        "application": "Flask",
        "environment": "AWS EKS",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
```

### requirements.txt

```text
Flask==3.1.1
pytest==8.3.5
```

### Create Python virtual environment

Run on MacBook:

```bash
mkdir ~/jenkins-flask-eks

cd ~/jenkins-flask-eks

python3 -m venv .venv

source .venv/bin/activate

python3 -m pip install -r requirements.txt
```

## 2️⃣ Unit Testing Using Pytest

Created unit tests to validate the Flask application endpoints.

### test_app.py

```python
from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to my Flask DevOps project!" in response.data

def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
```

### Execute tests locally

```bash
python3 -m pytest -v
```

Expected result:

```text
2 passed
```

The same tests are executed automatically by Jenkins before Docker image creation.

## 3️⃣ Docker Configuration

Created a Dockerfile to containerize the Flask application.

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5001

CMD ["python", "app.py"]
```

### .dockerignore

```text
.git
.venv
__pycache__
.pytest_cache
*.pyc
```

### Build Docker image

```bash
docker build -t flask-eks-app:v1 .
```

### Run Docker container

```bash
docker run -d \
  --name flask-container \
  -p 5001:5001 \
  flask-eks-app:v1
```

### Test application

```bash
curl http://localhost:5001/

curl http://localhost:5001/health
```

## 4️⃣ GitHub Integration

Created a GitHub repository:

https://github.com/pranayarotte5-dev/jenkins-flask-eks

### Git commands

```bash
git init

git add .

git commit -m "Initial Flask DevOps project"

git branch -M main

git remote add origin https://github.com/pranayarotte5-dev/jenkins-flask-eks.git

git push -u origin main
```

GitHub acts as the source code management system.

Jenkins retrieves the application source code from the main branch.

## 5️⃣ Amazon ECR Configuration

Created an Amazon ECR repository:

```text
flask-eks-app
```

### Create repository

```bash
AWS_PROFILE=devops-lab aws ecr create-repository \
  --repository-name flask-eks-app \
  --region us-east-1
```

### ECR registry

```text
462025067987.dkr.ecr.us-east-1.amazonaws.com
```

### Authenticate Docker with ECR

```bash
aws ecr get-login-password --region us-east-1 |
docker login --username AWS --password-stdin \
462025067987.dkr.ecr.us-east-1.amazonaws.com
```

### Tag Docker image

```bash
docker tag flask-eks-app:v1 \
462025067987.dkr.ecr.us-east-1.amazonaws.com/flask-eks-app:v1
```

### Push image to ECR

```bash
docker push \
462025067987.dkr.ecr.us-east-1.amazonaws.com/flask-eks-app:v1
```

In the Jenkins pipeline, the Jenkins build number is used as the image tag.

## 6️⃣ Amazon EKS Cluster

Created an Amazon EKS cluster using eksctl.

### Cluster configuration

- Cluster: `jenkins-eks-lab`
- Region: `us-east-1`
- Node group: `lab-workers`
- Instance type: `t3.medium`
- Minimum nodes: 1
- Maximum nodes: 2
- Managed node group
- OIDC enabled

### Representative cluster creation command

```bash
AWS_PROFILE=devops-lab eksctl create cluster \
  --name jenkins-eks-lab \
  --region us-east-1 \
  --nodegroup-name lab-workers \
  --node-type t3.medium \
  --nodes 1 \
  --nodes-min 1 \
  --nodes-max 2 \
  --managed \
  --with-oidc
```

### Configure kubectl

```bash
AWS_PROFILE=devops-lab aws eks update-kubeconfig \
  --region us-east-1 \
  --name jenkins-eks-lab
```

### Verify cluster

```bash
kubectl get nodes

kubectl get pods -A

kubectl config current-context
```

## 7️⃣ IAM Integration for Jenkins

Jenkins was running on an AWS EC2 instance.

Instead of configuring static AWS credentials in Jenkins, an IAM role was attached to the EC2 instance.

### IAM role

```text
Jenkins-EC2-ECR-EKS-Role
```

### IAM policy

```text
JenkinsECR-EKS-Policy
```

The role was configured with the required permissions for:

- ECR authentication.
- ECR image upload.
- ECR repository access.
- EKS cluster description.

An EKS access entry was created for the Jenkins EC2 IAM role.

The `AmazonEKSEditPolicy` was associated with the role and scoped to the `default` namespace.

### Verify Jenkins AWS identity

Run on Jenkins EC2:

```bash
aws sts get-caller-identity
```

This verifies the IAM identity being used by Jenkins.

## 8️⃣ Jenkins Pipeline Configuration

Created a Jenkins pipeline job:

```text
flask-eks-cicd
```

### Jenkins job configuration

| Setting | Value |
|---|---|
| Job type | Pipeline |
| Definition | Pipeline script from SCM |
| SCM | Git |
| Repository | https://github.com/pranayarotte5-dev/jenkins-flask-eks.git |
| Branch | */main |
| Script path | Jenkinsfile |
| Credentials | None required for the public repository |

The pipeline was executed using **Build Now**.

## 9️⃣ Jenkinsfile – Complete CI/CD Pipeline

```groovy
pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    environment {
        AWS_REGION     = 'us-east-1'
        AWS_ACCOUNT_ID = '462025067987'
        ECR_REPOSITORY = 'flask-eks-app'
        EKS_CLUSTER    = 'jenkins-eks-lab'
        K8S_NAMESPACE  = 'default'
        APP_NAME       = 'flask-app'
        IMAGE_TAG      = "${BUILD_NUMBER}"
        ECR_REGISTRY   = '462025067987.dkr.ecr.us-east-1.amazonaws.com'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t ${ECR_REPOSITORY}:${IMAGE_TAG} .'
            }
        }

        stage('AWS Identity Check') {
            steps {
                sh 'aws sts get-caller-identity'
            }
        }

        stage('Push Image to ECR') {
            steps {
                sh '''
                    aws ecr get-login-password --region ${AWS_REGION} |
                    docker login --username AWS --password-stdin ${ECR_REGISTRY}

                    docker tag ${ECR_REPOSITORY}:${IMAGE_TAG} ${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}

                    docker push ${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}
                '''
            }
        }

        stage('Configure EKS Access') {
            steps {
                sh '''
                    aws eks update-kubeconfig --region ${AWS_REGION} --name ${EKS_CLUSTER}
                    kubectl config current-context
                '''
            }
        }

        stage('Deploy to EKS') {
            steps {
                sh '''
                    kubectl apply -f k8s/ -n ${K8S_NAMESPACE}

                    kubectl set image deployment/${APP_NAME} ${APP_NAME}=${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG} -n ${K8S_NAMESPACE}
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    kubectl rollout status deployment/${APP_NAME} -n ${K8S_NAMESPACE} --timeout=180s

                    kubectl get pods -n ${K8S_NAMESPACE} -l app=${APP_NAME}

                    kubectl get services -n ${K8S_NAMESPACE}
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Flask application deployed to Amazon EKS!'
            echo "Docker image: ${ECR_REGISTRY}/${ECR_REPOSITORY}:${IMAGE_TAG}"
        }

        failure {
            echo 'FAILED: Pipeline failed. Check the stage logs above.'
        }
    }
}
```

## 🔟 Kubernetes Deployment

Created Kubernetes Deployment and Service manifests.

### k8s/deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: flask-app
  template:
    metadata:
      labels:
        app: flask-app
    spec:
      containers:
        - name: flask-app
          image: 462025067987.dkr.ecr.us-east-1.amazonaws.com/flask-eks-app:v1
          imagePullPolicy: Always
          ports:
            - containerPort: 5001
```

### k8s/service.yaml

```yaml
apiVersion: v1
kind: Service
metadata:
  name: flask-app-service
spec:
  type: ClusterIP
  selector:
    app: flask-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 5001
```

The application runs with two replicas.

The ClusterIP Service provides internal connectivity to the Flask pods.

Jenkins updates the Deployment image to the latest build-specific ECR image.

## 1️⃣1️⃣ Deployment Verification

Jenkins verifies the deployment using:

```bash
kubectl rollout status deployment/flask-app \
  -n default --timeout=180s
```

Check pods:

```bash
kubectl get pods -n default -l app=flask-app
```

Check services:

```bash
kubectl get services -n default
```

### Access application using port forwarding

On MacBook:

```bash
AWS_PROFILE=devops-lab kubectl port-forward \
  service/flask-app-service 8080:80
```

In another terminal:

```bash
curl http://localhost:8080/

curl http://localhost:8080/health
```

We used port forwarding because the application Service was configured as ClusterIP.

## 1️⃣2️⃣ Version 2 – Application Update

After successfully deploying Version 1, we updated the Flask application response to Version 2.

Updated application response:

```python
{
    "message": "Welcome to my Flask DevOps project - Version 2!",
    "application": "Flask",
    "environment": "AWS EKS",
    "version": "2",
    "status": "Running"
}
```

We also updated the unit tests to validate Version 2.

### Commit and push changes

```bash
git add app.py test_app.py

git commit -m "Release Flask application version 2"

git push origin main
```

Then we triggered the Jenkins pipeline again using Build Now.

Jenkins automatically:

1. Checked out the updated code.
2. Installed dependencies.
3. Executed unit tests.
4. Built a new Docker image.
5. Tagged the image using the Jenkins build number.
6. Pushed the image to ECR.
7. Updated the Kubernetes Deployment.
8. Verified the rollout.

## 1️⃣3️⃣ Kubernetes Rolling Update

Kubernetes Deployment supports rolling updates.

When a new image is deployed, Kubernetes gradually replaces old pods with new pods based on the Deployment strategy.

### Check rollout history

```bash
kubectl rollout history deployment/flask-app
```

### Check rollout status

```bash
kubectl rollout status deployment/flask-app
```

### Check pods

```bash
kubectl get pods -o wide
```

We successfully practiced updating the application from Version 1 to Version 2.

## 1️⃣4️⃣ Kubernetes Rollback

If a deployment introduces an issue, Kubernetes supports reverting to a previous Deployment revision.

### View revision history

```bash
kubectl rollout history deployment/flask-app
```

### Roll back to the previous revision

```bash
kubectl rollout undo deployment/flask-app
```

### Verify rollback

```bash
kubectl rollout status deployment/flask-app

kubectl get pods
```

We practiced rollback as part of the project.

## 🔍 Troubleshooting and Learnings

### 1. Python virtual environment issue on Jenkins

Installed the required venv package:

```bash
sudo apt update

sudo apt install -y python3.14-venv
```

### 2. AWS authentication

Used an IAM role attached to Jenkins EC2 instead of static AWS keys.

Verified using:

```bash
aws sts get-caller-identity
```

### 3. EKS authorization

Configured an EKS access entry for the Jenkins EC2 IAM role and associated the required EKS access policy.

### 4. ClusterIP access

Used port forwarding to access the application:

```bash
kubectl port-forward service/flask-app-service 8080:80
```

### 5. GitHub authentication

Resolved the Git push authentication issue using a GitHub fine-grained personal access token. No token was committed to the repository.

## 📊 Final CI/CD Pipeline Stages

| Stage | Description |
|---|---|
| Checkout | Fetch source code from GitHub |
| Install Dependencies | Create Python virtual environment and install packages |
| Unit Tests | Execute Pytest |
| Docker Build | Build application image |
| AWS Identity Check | Verify AWS IAM identity |
| Push Image to ECR | Authenticate, tag and push image |
| Configure EKS Access | Configure kubeconfig |
| Deploy to EKS | Apply manifests and update image |
| Verify Deployment | Verify rollout, pods and Service |

## 🎯 Project Outcomes

Successfully implemented and tested:

- End-to-end Jenkins CI/CD pipeline.
- GitHub source code integration.
- Python application testing using Pytest.
- Docker image creation.
- Amazon ECR image publishing.
- Jenkins EC2 IAM role integration.
- Amazon EKS access configuration.
- Automated Kubernetes deployment.
- Two-replica application deployment.
- Application Version 1 and Version 2 releases.
- Kubernetes rolling updates.
- Kubernetes rollback.

## 💡 Key Learnings

This hands-on project helped me understand how different DevOps tools integrate into a complete CI/CD workflow.

Key learning areas:

- Jenkins declarative pipelines.
- CI/CD automation.
- Docker image lifecycle.
- AWS IAM roles and permissions.
- Amazon ECR integration.
- Amazon EKS administration.
- Kubernetes Deployments and Services.
- Rolling updates and rollback.
- Application troubleshooting.

## 🔮 Future Enhancements

Potential improvements for future iterations:

- Configure GitHub webhooks for automatic pipeline triggers.
- Provision infrastructure using Terraform.
- Add Helm charts for Kubernetes deployments.
- Introduce SonarQube for code quality analysis.
- Add Trivy image vulnerability scanning.
- Configure Prometheus and Grafana monitoring.
- Implement deployment notifications.
- Explore ArgoCD for GitOps-based deployments.

---

**Project status:** Successfully implemented and tested. The EKS cluster used for the practical exercise has since been deleted to avoid ongoing AWS infrastructure charges.

**GitHub Repository:** https://github.com/pranayarotte5-dev/jenkins-flask-eks
