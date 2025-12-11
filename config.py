# config.py
"""
Configuration centralisée de l'application
"""

# URL de l'API
# API_URL = "https://junior237.app.n8n.cloud/webhook-test/f85520d5-94ae-454a-a4e1-87ef880dc31e"
API_URL = "https://junior237.app.n8n.cloud/webhook/f85520d5-94ae-454a-a4e1-87ef880dc31e"

# Headers par défaut
DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# Timeout des requêtes (en secondes)
REQUEST_TIMEOUT = 30

# Configuration Streamlit
PAGE_CONFIG = {
    "page_title": "Chatbot Assistant",
    "page_icon": "💬",
    "layout": "centered"
}
