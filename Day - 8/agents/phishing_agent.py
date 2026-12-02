
from config import ask_ai


def phishing_agent(state):

    message = state.get("input_text", "")

    if not message.strip():
        return {
            "phishing_result": {
                "risk_level": "INCONCLUSIVE",
                "analysis": "No message provided."
            }
        }

    prompt = f"""
    You are a cybersecurity analyst for logistics companies.

    Analyze the following message:

    MESSAGE:
    {message}

    Check for:
    1. Fake courier or delivery notifications.
    2. Suspicious tracking links.
    3. Urgent payment requests.
    4. Requests for OTP or passwords.
    5. Sender impersonation.
    6. Unusual invoice or shipment claims.

    Return:
    Risk Level: LOW / MEDIUM / HIGH / INCONCLUSIVE

    Findings:
    Explain the warning signs.

    Recommendations:
    Explain what the user should do.

    Do not invent evidence or claim fraud without proof.
    """

    result = ask_ai(prompt)

    return {
        "phishing_result": {
            "analysis": result
        }
    }
