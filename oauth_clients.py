def get_oauth_clients(apps):
    clients = []

    for app in apps:
        if app.get("signOnMode") == "OPENID_CONNECT":
            clients.append(app)

    return clients

def summarize_oauth_clients(clients):
    summary = []

    for client in clients:
        summary.append({
            "name": client.get("label", "Unknown"),
            "status": client.get("status", "Unknown"),
            "created": client.get("created", "Unknown"),
            "last_updated": client.get("lastUpdated", "Unknown"),
            "client_id": client.get("credentials", {}).get("oauthClient", {}).get("client_id", "Unknown")
        })

    return summary