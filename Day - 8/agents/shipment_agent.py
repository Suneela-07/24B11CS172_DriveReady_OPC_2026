
from config import ask_ai
from tools.shipment_monitor import monitor_shipment


def shipment_agent(state):

    shipment = state.get("shipment_data", {})

    findings = monitor_shipment(shipment)

    prompt = f"""
    You are a shipment security monitoring agent.

    Shipment data:
    {shipment}

    Technical findings:
    {findings}

    Explain:
    1. What unusual activity was identified?
    2. Why could it be suspicious?
    3. What should the logistics team verify?

    Return:
    Risk Level: LOW / MEDIUM / HIGH / INCONCLUSIVE
    Findings:
    Recommendations:

    Do not invent evidence or claim theft without proof.
    """

    ai_result = ask_ai(prompt)

    return {
        "shipment_result": {
            "technical_findings": findings,
            "ai_analysis": ai_result
        }
    }
