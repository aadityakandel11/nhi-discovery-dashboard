import os
from flask import Flask, render_template 
from dotenv import load_dotenv 
from users import get_users, find_service_accounts 
from applications import get_applications, summarize_applications
from oauth_clients import get_oauth_clients, summarize_oauth_clients
from risk_scorer import score_identity 

load_dotenv()

app = Flask(__name__)

API_TOKEN = os.getenv("OKTA_API_TOKEN")
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")

headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# Load everything once at startup 
print("Fetching data from Okta...")
users = get_users(OKTA_DOMAIN, headers)
service_accounts = find_service_accounts(users)
apps = get_applications(OKTA_DOMAIN, headers)
oauth_clients = summarize_oauth_clients(get_oauth_clients(apps))

print("Running risk scorer...")
risk_results = []
for sa in service_accounts:
    risk_score = score_identity(sa, is_service_account=True)
    risk_results.append(risk_score)

print("Ready. Starting Flask server...")

@app.route("/")
def dashboard():
    #Summary counts 
    high_risk_count = sum(1 for r in risk_results if r["risk_level"] in ["HIGH", "CRITICAL"])

    return render_template(
        "dashboard.html",
        users=users,
        service_accounts=service_accounts,
        oauth_clients=oauth_clients,
        risk_results=risk_results,
        high_risk_count=high_risk_count,
        okta_domain=OKTA_DOMAIN
    )

if __name__ == "__main__":
    app.run(debug=True)