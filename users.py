import requests

def get_users(domain, headers):
    url = f"https://{domain}/api/v1/users"
    response = requests.get(url, headers=headers)
    return response.json()

def find_service_accounts(users):
    service_accounts = []
    
    keywords = ["svc", "bot", "api", "service", "auto", "system", "test", "admin"]

    for user in users: 
        profile = user['profile']
        email = profile.get('email', '').lower()
        first_name = profile.get('firstName', '').lower()
        last_name = profile.get('lastName', '').lower()

        for keyword in keywords:
            if keyword in email or keyword in first_name or keyword in last_name:
                service_accounts.append(user)
                break

    return service_accounts