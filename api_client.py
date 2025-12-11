# api_client.py
"""
Module de gestion des appels à l'API du chatbot
"""

import requests
from typing import Dict, Optional
from datetime import datetime
import logging

# Configuration du logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChatbotAPIClient:
    """Client pour interagir avec l'API du chatbot"""
    
    def __init__(self, api_url: str, timeout: int = 30):
        """
        Initialise le client API.
        
        Args:
            api_url: URL de base de l'API
            timeout: Timeout des requêtes en secondes
        """
        self.api_url = api_url
        self.timeout = timeout
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    
    def send_message(
        self, 
        message: str, 
        session_id: str,
        metadata: Optional[Dict] = None
    ) -> Dict:
        """
        Envoie un message au chatbot.
        
        Args:
            message: Le message de l'utilisateur
            session_id: L'identifiant de session
            metadata: Métadonnées additionnelles (optionnel)
            
        Returns:
            Dict: La réponse de l'API
        """
        payload = {
            "message": message,
            "sessionId": session_id,
            "timestamp": datetime.now().isoformat()
        }
        
        # Ajout de métadonnées si fournies
        if metadata:
            payload["metadata"] = metadata
        
        try:
            logger.info(f"Envoi du message à l'API: {message[:50]}...")
            
            response = requests.post(
                self.api_url,
                json=payload,
                headers=self.headers,
                timeout=self.timeout
            )
            
            response.raise_for_status()
            response_data = response.json()
            
            logger.info(f"Réponse reçue avec succès: {response_data}")
            return {
                "success": True,
                "data": response_data.output
            }
            
        except requests.exceptions.Timeout:
            logger.error("Timeout lors de l'appel API")
            return {
                "success": False,
                "error": "La requête a pris trop de temps",
                "error_type": "timeout"
            }
            
        except requests.exceptions.HTTPError as e:
            logger.error(f"Erreur HTTP: {e}")
            return {
                "success": False,
                "error": f"Erreur serveur: {e.response.status_code}",
                "error_type": "http_error"
            }
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Erreur de connexion: {e}")
            return {
                "success": False,
                "error": "Impossible de se connecter à l'API",
                "error_type": "connection_error"
            }
            
        except ValueError as e:
            logger.error(f"Erreur de parsing JSON: {e}")
            return {
                "success": False,
                "error": "Réponse invalide du serveur",
                "error_type": "parse_error"
            }
