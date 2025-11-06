from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.cache import cache
from .models import Player, Podcast, Episode, RadioStation
from .utils import get_current_onair, radioplayer_request, get_radioplayer_now_playing



# -------------------------------
# Page d'accueil
# -------------------------------

from django.shortcuts import render
from django.core.cache import cache
from .utils import get_current_onair, radioplayer_request, get_radioplayer_now_playing
from .models import RadioStation

def home(request):
    # Récupère les infos du player MBStudio
    player = cache.get('current_onair')
    if not player:
        player = get_current_onair(source="mbstudio")
        # Assure-toi que player est toujours un dictionnaire, même en cas d'erreur
        if not isinstance(player, dict):
            player = {
                "current_title": "Erreur de connexion",
                "current_artist": "",
                "cover_image": "https://via.placeholder.com/150",
            }
        cache.set('current_onair', player, 60 * 5)  # Cache pour 5 minutes

    # Récupère les métadonnées "Now Playing" depuis RadioPlayer
    now_playing = cache.get('radioplayer_now_playing')
    if not now_playing:
        now_playing = get_radioplayer_now_playing()
        if not isinstance(now_playing, dict):
            now_playing = {"error": "Données non disponibles"}
        cache.set('radioplayer_now_playing', now_playing, 60 * 1)  # Cache pour 1 minute

    # Récupère les données RadioPlayer (liste des stations)
    radioplayer_data = cache.get('radioplayer_stations')
    if not radioplayer_data:
        radioplayer_data = radioplayer_request("/stations")
        if not isinstance(radioplayer_data, dict) or radioplayer_data.get("error"):
            radioplayer_data = []
        cache.set('radioplayer_stations', radioplayer_data, 60 * 15)  # Cache pour 15 minutes

    # Sauvegarde les stations en base de données (si ce n'est pas déjà fait)
    if not cache.get('radioplayer_stations_saved') and isinstance(radioplayer_data, list):
        for station in radioplayer_data:
            RadioStation.objects.update_or_create(
                name=station.get("name", ""),
                defaults={
                    "description": station.get("description", ""),
                    "stream_url": station.get("streamUrl", ""),
                    "logo": station.get("logo", ""),
                }
            )
        cache.set('radioplayer_stations_saved', True, 60 * 60 * 24)  # Cache pour 24h

    # Récupère les stations depuis la base de données pour affichage
    stations = RadioStation.objects.all()

    return render(
        request,
        "home.html",
        {
            "player": player,
            "stations": stations,
            "now_playing": now_playing,
        },
    )


# -------------------------------
# Podcasts
# -------------------------------
def podcast_list(request):
    """
    Liste tous les podcasts avec leurs épisodes.
    """
    podcasts = Podcast.objects.prefetch_related('episodes').all()
    return render(request, 'podcast.html', {'podcasts': podcasts})

# -------------------------------
# Détail d'un épisode
# -------------------------------
def episode_detail(request, episode_id):
    """
    Affiche le détail d'un épisode spécifique.
    """
    episode = get_object_or_404(Episode, id=episode_id)
    return render(request, 'episode_detail.html', {'episode': episode})

# -------------------------------
# Page contact
# -------------------------------
def contact(request):
    """
    Page de contact.
    """
    return render(request, 'contact.html')

# -------------------------------
# Page DJ Vision
# -------------------------------
def djvision(request):
    """
    Page DJ Vision.
    """
    return render(request, 'djvision.html')

# -------------------------------
# Détail d'un DJ / Player
# -------------------------------
def player_detail(request, slug):
    """
    Affiche le détail d'un DJ ou Player via son slug.
    """
    player = get_object_or_404(Player, slug=slug)
    return render(request, 'player_detail.html', {'player': player})

# -------------------------------
# API : Récupère les infos du player en direct (JSON)
# -------------------------------
def player_onair_json(request):
    """
    Renvoie les informations du player en direct au format JSON.
    """
    source = request.GET.get('source', 'mbstudio')
    data = get_current_onair(source=source)
    return JsonResponse(data)

# -------------------------------
# Détail d'une station RadioPlayer
# -------------------------------
def station_detail(request, station_id):
    """
    Affiche les détails d'une station RadioPlayer.
    """
    data = radioplayer_request(f"/stations/{station_id}")
    return render(request, "stations/detail.html", {"station": data})




