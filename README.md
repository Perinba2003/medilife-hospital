# 🏥 Medilife Hospital System

### Git-Based Version Control and DevOps Workflow

## 📌 Project Overview

Medilife Hospital is a Python-based Hospital Management System developed to demonstrate practical Git and GitHub version control workflows along with Docker containerization, automated testing, and Continuous Integration practices.

The project focuses on managing hospital modules while implementing structured development workflows using Git branches, commits, merging, conflict resolution, and GitHub Actions.

## 🎯 Project Objectives

- Implement Git-based version control.
- Practice branching and merging strategies.
- Understand merge conflict resolution.
- Manage source code using Git and GitHub.
- Containerize the application using Docker.
- Manage containers using Docker Compose.
- Automate testing using GitHub Actions.
- Maintain code quality through Pylint.
- Measure code coverage using Coverage.py.

## 🏥 Project Modules

| Module | Description |
|---|---|
| Patient Management | Patient-related operations |
| Appointment Management | Appointment-related operations |
| Billing Management | Billing operations |
| Admin Management | Administrative operations |

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Version Control | Git |
| Repository Hosting | GitHub |
| Operating System | Ubuntu Linux |
| Containerization | Docker |
| Container Management | Docker Compose |
| CI/CD Automation | GitHub Actions |
| Unit Testing | Python unittest |
| Code Coverage | Coverage.py |
| Code Quality | Pylint |
| Website | HTML |

## 🌿 Git Branching Strategy

The project follows a structured Git branching workflow.

- `main` – Main production branch.
- `develop` – Development integration branch.
- `feature/*` – Individual feature development.
- `release/v1.0` – Release preparation branch.

### Git Operations Practiced

- Repository initialization and cloning.
- Git add, commit, push and pull.
- Branch creation and switching.
- Branch merging.
- Merge conflict resolution.
- Git revert and reset.
- Git log and status.
- Remote repository management.

## 🐳 Docker Implementation

Docker is used to containerize the Python application.

### Docker Features

- Created a Dockerfile.
- Built Docker images.
- Created and managed Docker containers.
- Configured Docker Compose.
- Used environment variables in Docker Compose.
- Practiced Docker Bind Mounts.
- Verified live file updates inside containers.

## ⚙️ GitHub Actions – CI/CD

GitHub Actions is used to automate the development workflow.

### Implemented CI Features

- Automated workflow execution.
- Python environment setup.
- Automated unit test execution.
- Code coverage integration.
- Pylint code quality checking.
- Docker CI/CD automation.

## 🧪 Testing and Code Quality

Unit tests were implemented for the following modules:

- Hospital
- Patient
- Admin
- Appointment
- Billing

### Latest Testing Results

| Metric | Result |
|---|---|
| Total Unit Tests | 18 |
| Tests Passed | 18 |
| Code Coverage | 86% |
| Code Quality Tool | Pylint |

## 🌐 Website

The project includes a basic HTML page located in the `website/` directory.

It was used to verify Docker Bind Mount functionality and live file updates.

## 📂 Project Structure

```text
medilife-hospital/
│
├── .github/
│   └── workflows/
│
├── admin/
├── appointment/
├── billing/
├── patient/
├── tests/
├── website/
│   └── index.html
│
├── Dockerfile
├── compose.yaml
├── hospital.py
├── README.md
└── .gitignore
```

## 🚀 Getting Started

### 1. Clone Repository

```bash
git clone https://github.com/Perinba2003/medilife-hospital.git
```

### 2. Navigate to Project

```bash
cd medilife-hospital
```

### 3. Run Application

```bash
python3 hospital.py
```

### 4. Build Docker Image

```bash
docker build -t medilife-hospital .
```

### 5. Run Docker Compose

```bash
docker compose up --build
```

## 📚 Learning Outcomes

- Practical Git and GitHub experience.
- Understanding branching strategies.
- Docker image and container management.
- Docker Compose configuration.
- Automated testing and code coverage.
- Code quality analysis.
- CI/CD workflow implementation using GitHub Actions.

## 👨‍💻 Author

**Perinba V**

B.Sc. Computer Science Graduate

GitHub: [Perinba2003](https://github.com/Perinba2003)

---

*This project is developed for practical learning and demonstration of Git workflows and DevOps fundamentals.*
