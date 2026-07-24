# Azure AI Text Analysis

## Overview

This project demonstrates how to use Azure AI Foundry and Azure OpenAI to perform text analysis using Python.

The application connects to an Azure AI resource, securely loads configuration using environment variables, and processes text through an Azure-hosted language model.

This project was developed while following Microsoft Learn guidance and has been expanded with additional documentation, project structure, and improvements as part of my AI engineering portfolio.

---

## Features

- Connects to Azure AI Foundry
- Uses Azure OpenAI models deployed in Azure
- Stores secrets securely using a `.env` file
- Uses a Python virtual environment for dependency management
- Built with the official OpenAI Python SDK

---

## Technologies Used

- Python
- Azure AI Foundry
- Azure OpenAI
- OpenAI Python SDK
- python-dotenv
- Git
- GitHub
- Visual Studio Code

---

## Project Structure

```text
azure-ai-text-analysis/
│
├── .gitignore
├── .env.example
├── LICENSE
├── README.md
├── requirements.txt
├── main.py
└── .venv/
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` file

Add the following values:

```text
AZURE_OPENAI_ENDPOINT=
MODEL_DEPLOYMENT_NAME=
API_KEY=
```

---

## Future Improvements

- Add sentiment analysis
- Add language detection
- Add entity recognition
- Improve error handling
- Add automated tests
- Containerize with Docker

---

## What I Learned

This project helped me learn:

- Python virtual environments
- Secure configuration with environment variables
- Azure AI Foundry deployments
- Azure OpenAI integration
- Git and GitHub workflows
- Professional project organization

---

## License

This project is licensed under the MIT License.