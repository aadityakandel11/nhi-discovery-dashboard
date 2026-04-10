import requests
import os 
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv ("OKTA_API_TOKEN")
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")

headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

users_to_create = [
    #Real humans 
    {"firstName": "John", "lastName": "Smith", "email": "john.smith@demoorg.com", "login": "john.smith@demoorg.com"},
    {"firstName": "Sarah", "lastName": "Johnson", "email": "sarah.johnson@demoorg.com", "login": "sarah.johnson@demoorg.com"},
    {"firstName": "Michael", "lastName": "Chen", "email": "michael.chen@demoorg.com", "login": "michael.chen@demoorg.com"},
    {"firstName": "Emily", "lastName": "Davis", "email": "emily.davis@demoorg.com", "login": "emily.davis@demoorg.com"},
    {"firstName": "Carlos", "lastName": "Rivera", "email": "carlos.rivera@demoorg.com", "login": "carlos.rivera@demoorg.com"},

    #Service Accounts 
    {"firstName": "svc-backup", "lastName": "prod", "email": "svc-backup-prod@demoorg.com", "login": "svc-backup-prod@demoorg.com"},
    {"firstName": "api-github", "lastName": "actions", "email": "api-github-actions@demoorg.com", "login": "api-github-actions@demoorg.com"},
    {"firstName": "bot-slack", "lastName": "notfier", "email": "bot-slack-notifier@demoorg.com", "login": "bot-slack-notifier@demoorg.com"},
    {"firstName": "svc-datadog", "lastName": "monitor", "email": "svc-datadog-monitor@demoorg.com", "login": "svc-datadog-monitor@demoorg.com"},
    {"firstName": "system", "lastName": "reporter", "email": "system-reporter@demoorg.com", "login": "system-reporter@demoorg.com"},
    {"firstName": "system", "lastName": "reporter", "email": "system-reporter@demoorg.com", "login": "system-reporter@demoorg.com"},
    {"firstName": "api-salesforce", "lastName": "sync", "email": "api-salesforce-sync@demoorg.com", "login": "api-salesforce-sync@demoorg.com"},

]

def create_user(user_profile):
    url = f"https://{OKTA_DOMAIN}/api/v1/users?activate=false"
    body = {
        "profile": {
            "firstName": user_profile["firstName"],
            "lastName": user_profile["lastName"],
            "email": user_profile["email"],
            "login": user_profile["login"]
        }
    }
    response = requests.post(url, headers=headers, json=body)
    return response.status_code, response.json()

for user in users_to_create:
    status, result = create_user(user)
    if status == 200:
        print(f"Created: {user['firstName']} {user['lastName']}")
    else:
        print(f"Failed: {user['firstName']} {user['lastName']} | Error: {result.get('errorSummary', 'Unknown error')}")


