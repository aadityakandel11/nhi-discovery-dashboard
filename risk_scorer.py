import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def extract_signals(identity: dict, is_service_account: bool) -> dict:
    profile = identity.get("profile", {})

    return {
        "name": f"{profile.get('firstName', '')} {profile.get('lastName', '')}".strip(),
        "email": profile.get("email", "N/A"),
        "status": identity.get("status", "UNKNOWN"),
        "created": identity.get("created", "N/A"),
        "last_login": identity.get("lastLogin", None),
        "password_changed": identity.get("passwordChanged", None),
        "is_service_account": is_service_account,
    }

def build_prompt(signals: dict) -> str:
    last_login = signals.get("last_login") or "Never logged in"
    password_changed = signals.get("password_changed") or "Never"
    identity_type = "Service Account (Non-Human Identity)" if signals["is_service_account"] else "Human User"

    return f"""You are an IAM Security Analyst. Assess the following identity and return a structured risk evaluation.

Identity Details:
- Name: {signals["name"]}
- Email: {signals["email"]}
- Type: {identity_type}
- Status: {signals["status"]}
- Account Created: {signals["created"]}
- Last Login: {last_login}
- Password Last Changed: {password_changed}

Based on these signals, provide:
1. RISK_LEVEL: one of [LOW, MEDIUM, HIGH, CRITICAL]
2. EXPLANATION: 2-3 sentences explaining why this identity is risky or not
3. RECOMMENDATIONS: 2-3 specific, actionable remediation steps

Format your response exactly like this:
RISK_LEVEL: <level>
EXPLANATION: <explanation>
RECOMMENDATIONS: <recommendations>
"""

def parse_response(response_text: str, signals: dict) -> dict:
    lines = response_text.strip().split("\n")
    result = {
        "name": signals["name"],
        "email": signals["email"],
        "is_service_account": signals["is_service_account"],
        "risk_level": "UNKNOWN",
        "explanation": "",
        "recommendations": ""
    }

    lines = response_text.strip().split("\n")
    capture_recommendations = False

    for line in lines:
        if line.startswith("RISK_LEVEL:"):
            result["risk_level"] = line.replace("RISK_LEVEL:", "").strip()
            capture_recommendations = False
        elif line.startswith("EXPLANATION:"):
            result["explanation"] = line.replace("EXPLANATION:", "").strip()
            capture_recommendations = False
        elif line.startswith("RECOMMENDATIONS:"):
            result["recommendations"] = line.replace("RECOMMENDATIONS:", "").strip()
            capture_recommendations = True
        elif capture_recommendations and line.strip():
            result["recommendations"] += " " + line.strip()

    return result

def score_identity(identity: dict, is_service_account: bool = False) -> dict:
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    signals = extract_signals(identity, is_service_account)
    prompt = build_prompt(signals)

    message = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=512,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    response_text = message.choices[0].message.content
    return parse_response(response_text, signals)