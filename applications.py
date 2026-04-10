import requests

def get_applications(domain, headers):
    url = f"https://{domain}/api/v1/apps"
    response = requests.get(url, headers=headers)
    return response.json()

def summarize_applications(apps):
    summary = []

    for app in apps:
        summary.append({
            "name": app.get("label", "Unknown"),
            "status": app.get("status", "Unknown"),
            "created": app.get("created", "Unknown"),
            "last_updated": app.get("lastUpdated", "Unknown")
        })

        return summary
