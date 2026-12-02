# Day 8 – LogiShield AI: Multi-Agent Supervisor Architecture

## Project Overview

Day 8 focuses on implementing a multi-agent architecture for LogiShield AI using a supervisor-based approach.

The system consists of specialized agents that handle different cybersecurity tasks. A central supervisor identifies the requested analysis type and routes the input to the appropriate agent.

## Objectives

- Understand multi-agent architecture.
- Implement a central supervisor.
- Create specialized cybersecurity agents.
- Manage shared state between agents.
- Build a workflow using LangGraph.
- Implement human approval functionality.
- Maintain audit logs for tracking actions.

## Multi-Agent Architecture

The project includes the following specialized agents:

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Routes requests to the appropriate agent |
| Phishing Agent | Analyzes suspicious messages |
| URL Agent | Examines suspicious URLs |
| Invoice Agent | Identifies invoice irregularities |
| Shipment Agent | Checks unusual shipment status changes |
| Incident Agent | Supports incident management |

## Technologies Used

- Python
- LangGraph
- Groq API
- Streamlit
- Git and GitHub

## Project Structure

```text
Day - 8/
│
├── state.py
├── graph.py
├── approval.py
├── audit_logger.py
│
├── agents/
│   ├── supervisor.py
│   ├── phishing_agent.py
│   ├── url_agent.py
│   ├── invoice_agent.py
│   ├── shipment_agent.py
│   └── incident_agent.py
│
└── tools/
    ├── email_analyzer.py
    ├── url_checker.py
    ├── invoice_validator.py
    └── shipment_monitor.py
```

## Main Components

### 1. Supervisor Agent

The supervisor checks the requested analysis type and directs the request to the corresponding specialized agent.

### 2. Shared State

`state.py` defines the shared state structure used to pass information and analysis results between agents.

### 3. LangGraph Workflow

`graph.py` creates and compiles a LangGraph workflow with the supervisor as its main node.

### 4. Specialized Agents

Each agent handles a specific cybersecurity analysis task, such as phishing detection, URL analysis, invoice validation, or shipment monitoring.

### 5. Human Approval

`approval.py` provides a basic human approval mechanism for proposed actions.

### 6. Audit Logging

`audit_logger.py` records application actions to support activity tracking.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application from the main project directory:

```bash
python -m streamlit run app.py
```

## Learning Outcomes

- Understanding supervisor-based multi-agent systems.
- Implementing specialized AI agents.
- Managing shared state.
- Creating workflows using LangGraph.
- Understanding human-in-the-loop approval.
- Maintaining audit logs for security-related activities.

## Project

**LogiShield AI – Cybersecurity Protection Agent for Logistics Businesses**

*Note: The current supervisor uses rule-based routing to select specialized agents. The LangGraph workflow is implemented separately from the Streamlit dashboard.*
