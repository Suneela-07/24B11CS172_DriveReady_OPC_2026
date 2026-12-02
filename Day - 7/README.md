# Day 7 – LogiShield AI: Project Setup and Secure Configuration

## Project Overview

LogiShield AI is a cybersecurity protection application designed to help logistics and courier businesses identify potential security threats.

It uses AI-powered analysis to examine suspicious messages, URLs, invoices, and shipment-related activities.

## Objectives

- Set up a structured Python project using VS Code.
- Create and configure a Python virtual environment.
- Manage project dependencies using `requirements.txt`.
- Configure Groq API integration.
- Store sensitive credentials securely using environment variables.
- Implement a `.gitignore` file to prevent sensitive files from being uploaded to GitHub.
- Develop a Streamlit-based dashboard.

## Technologies Used

- Python
- Streamlit
- Groq API
- Python-dotenv
- Git and GitHub
- VS Code

## Project Files

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `config.py` | Groq API configuration |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `test_connection.py` | Tests the Groq API connection |

## Secure Configuration

API credentials are stored in a local `.env` file and accessed through environment variables.

Example:

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

The `.env` file is excluded from GitHub using `.gitignore`.

## How to Run

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

2. Configure your `.env` file with your Groq API key.

3. Start the Streamlit application:

```bash
python -m streamlit run app.py
```

## Learning Outcomes

- Understanding Python project organization.
- Working with virtual environments and dependencies.
- Managing API credentials securely.
- Integrating an LLM through the Groq API.
- Creating a basic cybersecurity dashboard.

## Project

**LogiShield AI – Cybersecurity Protection Agent for Logistics Businesses**
