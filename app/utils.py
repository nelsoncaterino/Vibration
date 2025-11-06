# utils.py
import requests
import os
from django.conf import settings

def get_current_onair(source="mbstudio"):
    """
    Récupère les informations du titre en cours de lecture depuis MBStudio ou une autre source.
    Args:
        source (str): La source des données ("mbstudio" ou autre).
    Returns:
        dict: Un dictionnaire contenant les informations du titre en cours.
    """
    if source == "mbstudio":
        # Exemple : Récupérer les données depuis une API MBStudio
        # Remplace cette URL par celle de ton API MBStudio
        api_url = "https://ton-api-mbstudio.com/nowplaying"
        try:
            response = requests.get(api_url)
            response.raise_for_status()
            data = response.json()
            return {
                "current_title": data.get("title", "Titre inconnu"),
                "current_artist": data.get("artist", "Artiste inconnu"),
                "cover_image": data.get("cover", "https://via.placeholder.com/150"),
            }
        except requests.exceptions.RequestException as e:
            return {
                "current_title": "Erreur de connexion",
                "current_artist": "",
                "cover_image": "https://via.placeholder.com/150",
            }
    else:
        # Logique pour une autre source (par exemple, RadioPlayer)
        return {
            "current_title": "Titre par défaut",
            "current_artist": "Artiste par défaut",
            "cover_image": "https://via.placeholder.com/150",
        }

def radioplayer_request(endpoint):
    """
    Effectue une requête à l'API RadioPlayer.
    Args:
        endpoint (str): Le chemin de l'endpoint (ex: "/stations").
    Returns:
        dict: Les données JSON retournées par l'API ou un dictionnaire d'erreur.
    """
    api_key = getattr(settings, "RADIOPLAYER_API_KEY", os.getenv("RADIOPLAYER_API_KEY"))
    base_url = "https://api.radioplayer.com/v2"  # À adapter selon la documentation
    url = f"{base_url}{endpoint}"

    try:
        headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


def get_radioplayer_now_playing(station_id=None):
    """
    Récupère les métadonnées "Now Playing" depuis l'API RadioPlayer.
    Args:
        station_id (str, optional): L'ID de la station. Si None, utilise un endpoint par défaut.
    Returns:
        dict: Les métadonnées du titre en cours ou un dictionnaire d'erreur.
    """
    url = f"https://api.radioplayer.be/metadata/nowplaying/{station_id}" if station_id else "https://ingest.radioplayer.be/ingestor/metadata/v1/np/"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Lève une erreur si la requête échoue
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}