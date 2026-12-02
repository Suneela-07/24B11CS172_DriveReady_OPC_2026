
from config import ask_ai
from tools.url_checker import analyze_url


def url_agent(state):

    url = state.get("input_text", "").strip()

    if not url:
        return {
            "url_result": {
                "risk_level": "INCONCLUSIVE",
                "technical_findings": ["No URL provided."],
                "ai_analysis": "Please provide a URL."
            }
        }

    technical_findings = analyze_url(url)

    prompt = f"""
    You are a cybersecurity URL analysis agent
    for logistics businesses.

    Analyze this URL:

    {url}

    Python technical findings:
    {technical_findings}

    Check for:
    1. Suspicious domain structure.
    2. Possible courier impersonation.
    3. Suspicious payment or login paths.
    4. Unusual URL patterns.
    5. Potential phishing indicators.

    Return:

    Risk Level: LOW / MEDIUM / HIGH / INCONCLUSIVE

    Findings:
    Explain the warning signs.

    Recommendations:
    Explain safe actions.

    IMPORTANT:
    - Do not claim a website is malicious without evidence.
    - A keyword alone does not prove a URL is dangerous.
    - Do not claim you checked live website reputation.
    - Explain uncertainty clearly.
    """

    ai_result = ask_ai(prompt)

    return {
        "url_result": {
            "technical_findings": technical_findings,
            "ai_analysis": ai_result
        }
    }
