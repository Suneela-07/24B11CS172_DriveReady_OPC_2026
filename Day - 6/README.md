# 🛡️ ScamShield – Day 6: Workflows, Planning and LangGraph

## Overview

Day 6 focuses on organizing ScamShield using structured AI workflows and LangGraph.

Instead of handling every request through one general-purpose agent, ScamShield classifies incoming messages and routes them to the appropriate analysis path.

The workflow supports suspicious message analysis, URL inspection and general cybersecurity questions.

## Learning Objectives

- Understand workflows vs AI agents.
- Learn basic planning techniques.
- Implement intent classification.
- Define shared workflow state using TypedDict.
- Create nodes and edges using LangGraph.
- Implement conditional routing.
- Visualize graph execution.
- Stream workflow updates.
- Integrate focused agents into a workflow.

## Concepts Covered

### 1. Workflows vs Agents

- Workflow: Follows a predefined sequence of steps.
- Agent: Uses an LLM to decide how to handle a task, potentially using tools.

ScamShield combines structured workflow routing with specialized agents.

### 2. Planning Techniques

- Chain-of-Thought (CoT)
- ReAct
- Plan-and-Execute

These approaches introduce different ways of organizing reasoning and task execution.

### 3. Intent Classification

ScamShield classifies incoming requests into three categories:

| Intent | Description |
|---|---|
| `message_scan` | Analyze suspicious SMS, WhatsApp messages and emails |
| `url_check` | Inspect potentially suspicious website URLs |
| `other` | Handle general cybersecurity questions |

Pydantic and Literal are used to define structured classification output.

### 4. LangGraph State

A shared state is defined using TypedDict.

It maintains:
- User message
- Detected intent
- Agent response

### 5. Nodes and Edges

The workflow uses nodes for individual processing tasks and edges to connect those tasks.

### 6. Conditional Edges

After classification, the workflow routes the request to the appropriate processing node.

```text
                  User Message
                       |
                       v
               Intent Classifier
                       |
                Conditional Router
                       |
          +------------+------------+
          |            |            |
          v            v            v
      Message Scan   URL Check    Other
        Agent         Agent      Response
          |            |            |
          +------------+------------+
                       |
                       v
                      END
```

### 7. Graph Visualization and Streaming

LangGraph provides graph visualization to understand the workflow structure.

Streaming allows individual workflow updates to be observed as the graph executes.

### 8. Focused Agents

**Message Scan Agent**

- Analyzes suspicious messages.
- Identifies urgency and threatening language.
- Recognizes requests for OTPs, passwords and banking information.
- Explains suspicious indicators.
- Suggests safe actions.
- Uses the cybersecurity knowledge search tool.

**URL Check Agent**

- Inspects website URL structures.
- Identifies suspicious hostname characteristics.
- Checks for potentially misleading URL patterns.
- Explains possible risks.
- Recommends safe browsing practices.

**Other Response Node**

Provides a fixed response for general questions or requests outside the supported analysis categories.

## Technologies Used

- Python
- Google Colab
- Groq LLM
- LangChain
- LangGraph
- Pydantic
- TypedDict
- JSON

## Testing and Validation

The workflow is tested using three types of inputs:

1. Suspicious message – expected route: `message_scan`
2. Website URL – expected route: `url_check`
3. General cybersecurity question – expected route: `other`

Additional validation includes:

- Testing all three workflow paths.
- Checking intent classification.
- Visualizing the workflow graph.
- Streaming graph updates.
- Saving streamed output as a JSON file.

## Important Implementation Notes

- The Day 6 notebook is designed to run independently of the Day 5 notebook.
- It uses a small local cybersecurity knowledge dictionary.
- The knowledge search tool is a simple local lookup implementation, not a live external threat-intelligence service.
- URL inspection checks structural warning signs only; it does not verify live domain reputation.
- AI-generated risk assessments should be treated as guidance, not definitive proof of fraud.

## Future Improvements

- Integrate the Day 5 ChromaDB knowledge base into the Day 6 agents.
- Add live URL reputation checking through a trusted threat-intelligence API.
- Improve intent classification with more test cases.
- Add email and message file upload support.
- Develop a simple user interface.
- Generate downloadable scam analysis reports.

