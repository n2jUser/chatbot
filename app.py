import streamlit as st
import requests
import uuid
from datetime import datetime

# Configuration de la page Streamlit
st.set_page_config(
    page_title="Chatbot Assistant",
    page_icon="💬",
    layout="centered"
)

# Configuration de l'API
# API_URL = "https://junior237.app.n8n.cloud/webhook-test/f85520d5-94ae-454a-a4e1-87ef880dc31e"  # Remplacez par votre URL d'API
API_URL = "https://junior237.app.n8n.cloud/webhook/f85520d5-94ae-454a-a4e1-87ef880dc31e"

# Initialisation de la session Streamlit
# st.session_state permet de conserver les données entre les reruns
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": " Bonjour ! Je suis l'assistant virtuel de Junior.\n\nJe suis là pour vous faire découvrir son **parcours professionnel**, ses **compétences techniques** et ses **projets** les plus marquants.\n\nN'hésitez pas à me poser toutes vos questions ! "
        }
    ]  # Historique des messages avec message d'introduction
if "session_id" not in st.session_state:
    # Génération d'un ID unique pour cette conversation
    st.session_state.session_id = str(uuid.uuid4())

def call_chatbot_api(user_message: str, session_id: str) -> dict:
    """
    Envoie un message à l'API et récupère la réponse.
    
    Args:
        user_message: Le message de l'utilisateur
        session_id: L'identifiant unique de la session
    
    Returns:
        dict: La réponse de l'API
    """
    try:
        # Préparation du payload JSON à envoyer
        payload = {
            # "message": user_message,
            "chatInput": user_message,
            "sessionId": session_id,
            "action": "sendMessage",
            "timestamp": datetime.now().isoformat()
        }
        
        # Envoi de la requête POST à l'API
        response = requests.post(
            API_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30  # Timeout de 30 secondes
        )
        
        # Vérification du statut de la réponse
        response.raise_for_status()
        print(f"la reponse est la suivante {response.json()}")
        
        # Retour de la réponse JSON
        return response.json()
        
    except requests.exceptions.RequestException as e:
        # Gestion des erreurs réseau ou API
        st.error(f"Erreur de connexion à l'API : {str(e)}")
        return {
            "response": "Désolé, je ne peux pas répondre pour le moment. Erreur de connexion.",
            "error": True
        }

def display_chat_history():
    """
    Affiche l'historique complet de la conversation.
    """
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Interface utilisateur
st.title("💬 Chatbot Assistant")
st.caption("Posez vos questions et obtenez des réponses instantanées")

# Affichage de l'ID de session (optionnel, pour debug)
with st.sidebar:
    st.subheader("Informations de session")
    st.text(f"Session ID: {st.session_state.session_id[:8]}...")
    
    # Bouton pour réinitialiser la conversation
    if st.button("🔄 Nouvelle conversation"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": " Bonjour ! Je suis l'assistant virtuel de Junior.\n\nJe suis là pour vous faire découvrir son **parcours professionnel**, ses **compétences techniques** et ses **projets** les plus marquants.\n\nN'hésitez pas à me poser toutes vos questions !"
            }
        ]
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()
    
    st.divider()
    st.caption(f"Messages échangés: {len(st.session_state.messages)}")

# Affichage de l'historique des messages
display_chat_history()

# Zone de saisie du message utilisateur
if prompt := st.chat_input("Tapez votre message ici..."):
    # Ajout du message utilisateur à l'historique
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    
    # Affichage immédiat du message utilisateur
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Affichage du message de l'assistant avec un spinner
    with st.chat_message("assistant"):
        with st.spinner("Réflexion en cours..."):
            # Appel à l'API
            api_response = call_chatbot_api(prompt, st.session_state.session_id)
            
            # Extraction de la réponse
            bot_message = api_response.get("output", "Pas de réponse disponible.")
            
            # Affichage de la réponse
            st.markdown(bot_message)
    
    # Ajout de la réponse de l'assistant à l'historique
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_message
    })
    
    # Rerun pour actualiser l'affichage (optionnel)
    # st.rerun()