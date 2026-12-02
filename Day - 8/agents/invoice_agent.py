
from config import ask_ai
from tools.invoice_validator import validate_invoice


TRUSTED_VENDORS = {
    "abc logistics": {
        "bank_account": "1234567890",
        "max_amount": 100000
    },
    "fast transport": {
        "bank_account": "9876543210",
        "max_amount": 150000
    }
}

PREVIOUS_INVOICES = [
    "INV1001",
    "INV1002"
]


def invoice_agent(state):

    invoice = state.get("invoice_data", {})

    findings = validate_invoice(
        invoice,
        TRUSTED_VENDORS,
        PREVIOUS_INVOICES
    )

    prompt = f"""
    You are an invoice security analysis agent.

    Invoice information:
    {invoice}

    Python validation findings:
    {findings}

    Explain:
    1. What issues were identified?
    2. Why could they create a payment risk?
    3. What should the finance team verify?

    Return:
    Risk Level: LOW / MEDIUM / HIGH / INCONCLUSIVE
    Findings:
    Recommendations:

    Do not invent evidence.
    Do not claim fraud is confirmed.
    A mismatch should be treated as a warning
    requiring human verification.
    """

    ai_result = ask_ai(prompt)

    return {
        "invoice_result": {
            "technical_findings": findings,
            "ai_analysis": ai_result
        }
    }
