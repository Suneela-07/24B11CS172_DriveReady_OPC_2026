
from agents.phishing_agent import phishing_agent
from agents.url_agent import url_agent
from agents.invoice_agent import invoice_agent
from agents.shipment_agent import shipment_agent


def supervisor(state):

    analysis_type = state.get("analysis_type", "").lower()

    if analysis_type == "phishing":
        return phishing_agent(state)

    elif analysis_type == "url":
        return url_agent(state)

    elif analysis_type == "invoice":
        return invoice_agent(state)

    elif analysis_type == "shipment":
        return shipment_agent(state)

    else:
        return {
            "final_report": (
                "Unknown analysis type. "
                "Choose phishing, url, invoice or shipment."
            )
        }
