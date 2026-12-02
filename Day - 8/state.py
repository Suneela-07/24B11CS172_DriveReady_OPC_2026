
from typing import TypedDict, List


class LogiShieldState(TypedDict, total=False):
    input_text: str
    analysis_type: str

    phishing_result: dict
    url_result: dict
    invoice_result: dict
    shipment_result: dict

    findings: List[str]
    recommendations: List[str]

    risk_level: str
    final_report: str

    human_approval: bool
