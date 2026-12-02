
from urllib.parse import urlparse
import ipaddress


SUSPICIOUS_KEYWORDS = [
    "verify",
    "urgent",
    "payment",
    "login",
    "account",
    "delivery",
    "tracking",
    "parcel"
]


def analyze_url(url):

    findings = []

    url = url.strip()

    if not url:
        return ["No URL provided."]

    if any(char.isspace() for char in url):
        return ["URL contains whitespace and may be invalid."]

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ["http", "https"]:
            return ["Invalid or unsupported URL scheme."]

        if not parsed.hostname:
            return ["URL does not contain a valid hostname."]

        hostname = parsed.hostname.lower()

        if parsed.username or parsed.password:
            findings.append(
                "URL contains embedded username or password."
            )

        if parsed.scheme == "http":
            findings.append(
                "URL does not use HTTPS encryption."
            )

        try:
            ipaddress.ip_address(hostname)
            findings.append(
                "URL uses an IP address instead of a domain name."
            )
        except ValueError:
            pass

        if hostname.startswith("xn--") or ".xn--" in hostname:
            findings.append(
                "Domain contains internationalized characters."
            )

        if len(url) > 100:
            findings.append(
                "URL is unusually long."
            )

        for word in SUSPICIOUS_KEYWORDS:
            if word in url.lower():
                findings.append(
                    f"Suspicious keyword found: {word}"
                )

        if not findings:
            findings.append(
                "No basic URL warning signs detected."
            )

    except Exception:
        findings.append("Unable to parse the URL.")

    return findings
