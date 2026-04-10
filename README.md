# NHI Discovery Dashboard

A Python-based security tool that connects to an Okta tenant, automatically discovers and classifies non-human identities (service accounts, OAuth clients), and generates AI-powered risk assessments — displayed in a Flask web dashboard.

![Dashboard Screenshot](assets/dashboard-screenshot.png)

## The Problem 

In eneterprise environments, non-humnan identites (NHIs) - service accounts, API intergrations, and bots - accumulate over time with no standardized lifecycle management. Security teams often lack visibility into:

-Which service accounts exist and who owns them 
-Whether credentials have ever been rotated 
-Which identities have never been used but still have active access 
-What the actual risk level of each identity is 

Tradtional IAM tools surface these identities but leave risk interpretation to the analyst. This tool automates both discovery and risk explanation. 

## Features 

- **Automated NHI Discovery** - connects to Okta API and inventories all users, service accounts, and OAuth clients
- **Keyword-based Classification** - flags service accounts using pattern matching on names and emails 
- **AI-Powered Risk Scoring** - uses an LLM to generate natural language risk explanations and remediation reccomendations for each flagged identity
- **Zero Repeat API Calls** - data loads once at server for fast dashboard performance 

## Tech Stack

| Component | Technology |
|-----------|------------|
|Language | Python 3 |
|Identity Procider | Okta API |
|AI Risk Scoring | Groq API (Llama 3.1) |
|Web Framework | Flask |
|Frontend | HTML, CSS (no framework) |
|Config Management | python-dotenv 

## Setup 

### Prerequisites
- Python 3.8+
- An Okta developer tenant ([sign up free](https://developer.okta.com))
- A groq API key ([sign up free] (https://console.groq.com))

### Installation 

1. Clone the repository 
```bash 
git clone https://github.com/aadityakandel11/nhi-discovery-dashboard.git
cd nhi-discovery-dashboard
```
2. Install dependencies
```bash
pip install -r requirements.txt 

3. Configure environment variables 
```bash
cp .env.example.env
```
Then open '.env' and fill in your credentials. 

4. Run the dashboard
```bash
python3 app.py
```

5. Open your browser and go to `http://127.0.0.1:5000`

## Known Limitations 

- **Limited risk signals** - all demo accounts are in STAGED status with no login history, which casuses the AI to flag most identities as medium/high risk. In a production environment with richer signal data (last login, app assignments, MFA status), scoring accuracy would improve significantly.
- **Keyword-based classification** -service account detection relies on name/email pattern matching. Accounts that don't follow naming conventions will be missed. 
- **No authentication** - the dashboard has no login page. Not suitable for production deployment without adding authentication middleware.
- **Single tenant** - currently scoped to one Okta tenant. Multi-tenant support would require architectural changes. 

## Future Improvements 
- Add MFA enrollement status and app assignement count as additional risk signals 
- Implement human sponsor mapping - automaticlaly infer who owns each service account 
- Add authentication to the dashboard for secure deployment 
- Expand beyound Okta to support Azure AD and AWS IAM 
- Add automated remediation via Okta Workflows integration 
- Export risk report as PDF or CSV

## Author 
**Aaditya Kandel**
IAM security Analyst | Comptia Security + | Incoming M.S Information Security @ Cal Poly Pomona 
[GitHub](https://github.com/aadityakandel11) | [LinkedIn](www.linkedin.com/in/aaditya-kandel)
