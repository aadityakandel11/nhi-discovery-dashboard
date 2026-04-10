import os 
from dotenv import load_dotenv  
from risk_scorer import score_identity
from users import get_users, find_service_accounts
from applications import get_applications, summarize_applications
from oauth_clients import get_oauth_clients, summarize_oauth_clients 

load_dotenv()

API_TOKEN = os.getenv("OKTA_API_TOKEN")
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")

headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# Pull all data 
print("\n---USERS ---")
users = get_users(OKTA_DOMAIN, headers)
for user in users:
    profile = user['profile']
    print(f"Name: {profile['firstName']} {profile['lastName']} | Email: {profile['email']} | Status: {user['status']}")

print("\n---SERVICE ACCOUNTS ---")
service_accounts = find_service_accounts(users)
if service_accounts:
    for sa in service_accounts:
        profile = sa['profile']
        print(f"Name: {profile['firstName']} {profile['lastName']} | Email: {profile['email']} | Status: {sa['status']}")
else:
    print("No service accounts detected")

print("\n---APPLICATIONS---")
apps = get_applications(OKTA_DOMAIN, headers)
for app in summarize_applications(apps):
    print(f"App: {app['name']} | Status: {app['status']} | Created: {app['created']}")


print("\n---OAUTH CLIENTS---")
clients = get_oauth_clients(apps)
for client in summarize_oauth_clients(clients):
    print(f"Client: {client['name']} | Status: {client['status']} | Created: {client['created']}")

# Phase 3 - Risk Scoring 
print("\n--RISK SCORES (SERVICE ACCOUNTS) ---")
for sa in service_accounts:
    result = score_identity(sa, is_service_account=True)
    print(f"\nIdentity: {result['name']} ({result['email']})")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Explanation: {result['explanation']}")
    print(f"Recommendations: {result['recommendations']}")
