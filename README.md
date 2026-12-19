# Automated CI/CD Pipeline with Docker, Kubernetes, Prometheus & Grafana

\<p align="center">   \<strong>A practical DevOps project demonstrating automated testing, containerization, CI/CD automation, Kubernetes orchestration, and monitoring.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.11-blue?logo=python](https://img.shields.io/badge/Python-3.11-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)" />   \<img src="[https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes)" />   \<img src="[https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?logo=githubactions](https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?logo=githubactions)" />   \<img src="[https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus)" />   \<img src="[https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana)" /> \</p>

## Project Overview

This project implements an automated DevOps workflow for a Python Flask application.

It uses GitHub Actions to automate application testing and Docker image publishing, Docker to package the application, Kubernetes to deploy and manage application containers, and Prometheus and Grafana for infrastructure monitoring and visualization.

**Developer:** Pranit Krushna Lad

**GitHub Repository:** [https://github.com/pranittlad/automated-devops-cicd-pipeline](https://github.com/pranittlad/automated-devops-cicd-pipeline)

**Docker Hub:** [https://hub.docker.com/r/pranittladdd/devops-cicd-app](https://hub.docker.com/r/pranittladdd/devops-cicd-app)

## Architecture

```text
             Developer
                 |
                 v
          GitHub Repository
                 |
                 v
          GitHub Actions
                 |
          Automated Testing
              Pytest
                 |
           Tests Passed?
                 |
                 v
          Docker Build
                 |
                 v
             Docker Hub
                 |
                 v
          Kubernetes Cluster
                 |
          +------+------+
          |             |
        Pod 1         Pod 2
          |             |
          +------+------+
                 |
          Kubernetes Service
                 |
                 v
           Flask Application

       Monitoring Infrastructure
                 |
             Prometheus
                 |
              Grafana
```

## Technology Stack

| Technology     | Purpose                       |
| -------------- | ----------------------------- |
| Python         | Backend development           |
| Flask          | Web application               |
| Pytest         | Automated testing             |
| Docker         | Containerization              |
| Docker Hub     | Image registry                |
| Git & GitHub   | Version control               |
| GitHub Actions | CI/CD automation              |
| Kubernetes     | Container orchestration       |
| Helm           | Kubernetes package management |
| Prometheus     | Metrics collection            |
| Grafana        | Monitoring visualization      |
| Ubuntu / WSL2  | Development environment       |

## Features

- Automated Python testing using Pytest.
- GitHub Actions CI/CD workflow.
- Automated Docker image build and publishing.
- Docker Hub authentication using GitHub Secrets.
- Kubernetes deployment with two replicas.
- Kubernetes NodePort service.
- Application readiness and liveness probes.
- Prometheus-based infrastructure monitoring.
- Grafana monitoring interface.
- Kubernetes resource and pod monitoring.

## CI/CD Pipeline

The GitHub Actions workflow performs the following stages:

1. Checks out the source code.
2. Sets up Python 3.11.
3. Installs application dependencies.
4. Executes automated Pytest test cases.
5. Authenticates with Docker Hub using repository secrets.
6. Builds the Docker image.
7. Publishes the image with `latest` and commit SHA tags.

The Docker job runs only when the test job succeeds and the workflow is triggered by a push to the `main` branch.

## Docker

Build the application image:

```bash
docker build -t devops-cicd-app:v1 .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name devops-app devops-cicd-app:v1
```

Docker Hub image:

```text
pranittladdd/devops-cicd-app:latest
```

## Kubernetes Deployment

The application is deployed using Kubernetes with two replicas.

**Deployment configuration:**

- Deployment: `devops-cicd-app`
- Replicas: 2
- Container port: 5000
- Service: `devops-cicd-service`
- Service type: NodePort
- NodePort: 30080

Apply Kubernetes manifests:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Verify deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Access the application using port forwarding:

```bash
kubectl port-forward service/devops-cicd-service 8080:5000
```

Application URL:

[http://localhost:8080](http://localhost:8080)

## Application Endpoints

| Endpoint  | Description              |
| --------- | ------------------------ |
| `/`       | Welcome message          |
| `/health` | Application health check |
| `/about`  | Project information      |

Example response:

```json
{
  "message": "Welcome to my DevOps project!",
  "project": "Automated CI/CD Pipeline",
  "status": "running"
}
```

## Monitoring with Prometheus & Grafana

The Prometheus Community Kubernetes monitoring stack was installed using Helm.

Components include:

- Prometheus
- Grafana
- Prometheus Operator
- Kube State Metrics
- Node Exporter

Check monitoring pods:

```bash
kubectl get pods -n monitoring
```

Access Grafana:

```bash
kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80
```

Open:

[http://localhost:3000](http://localhost:3000)

The monitoring setup provides the foundation for Kubernetes infrastructure metrics and Grafana dashboards.

### Grafana Dashboard Preview



*Illustrative dashboard concept. Replace this preview with a screenshot of your actual configured Grafana dashboard.*

## Project Structure

```text
devops-cicd-project/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── tests/
│   └── test_app.py
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── monitoring-values.yaml
│
├── docs/
│   └── grafana-dashboard.png
│
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Challenges & Solutions

| Challenge                         | Solution                                     |
| --------------------------------- | -------------------------------------------- |
| Docker Hub authentication failure | Configured repository secrets                |
| Missing Python requirements file  | Corrected dependency path                    |
| Kubernetes API connection failure | Configured Docker Desktop Kubernetes context |
| Local NodePort access issue       | Used Kubernetes port forwarding              |

## Project Results

Successfully implemented and verified:

- Flask application running in Docker.
- Automated tests passing in GitHub Actions.
- Docker image published to Docker Hub.
- Kubernetes cluster operational.
- Two application replicas running.
- Kubernetes service created.
- Application accessible through port forwarding.
- Prometheus and Grafana monitoring components running.

## Future Enhancements

- Terraform for Infrastructure as Code.
- Automated Kubernetes deployment from GitHub Actions.
- Custom Grafana dashboards.
- Prometheus alerting rules.
- Application-level metrics.
- Centralized logging.
- Cloud deployment using AWS or Azure.

## Skills Demonstrated

DevOps | CI/CD | Linux | Python | Flask | Pytest | Docker | Docker Hub | Git | GitHub Actions | Kubernetes | Helm | Prometheus | Grafana | Troubleshooting

## Author

**Pranit Krushna Lad**

Junior DevOps Engineer | Cloud Computing | CI/CD Automation

GitHub: [https://github.com/pranittlad](https://github.com/pranittlad)

---

\<p align="center">   \<strong>Learning by building. Automating by practicing. Growing through DevOps.\</strong> \</p>
