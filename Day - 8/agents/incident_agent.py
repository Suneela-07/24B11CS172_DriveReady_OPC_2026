
from database.db import add_incident, get_all_incidents


def incident_agent(state):

    incident_type = state.get("analysis_type", "general")

    description = state.get("input_text", "No description provided.")

    result = (
        state.get("phishing_result")
        or state.get("url_result")
        or state.get("invoice_result")
        or state.get("shipment_result")
        or {}
    )

    risk_level = result.get("risk_level", "INCONCLUSIVE")

    findings = result.get("technical_findings", [])

    recommendations = result.get("recommendations", [])

    incident_id = add_incident(
        incident_type,
        description,
        risk_level,
        str(findings),
        str(recommendations)
    )

    return {
        "incident_id": incident_id,
        "final_report": (
            f"Incident #{incident_id} successfully recorded."
        )
    }
