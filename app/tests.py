from django.test import TestCase, Client
from django.urls import reverse
from .models import VisitorEvent, BlockedIP, SuspiciousScore


class SecurityMiddlewareTests(TestCase):

    def test_logging_and_scoring(self):
        # Création d’un client de test
        c = Client(REMOTE_ADDR='127.0.0.1')
        
        # Appel d’une URL (ici la page d’accueil)
        response = c.get(reverse('home'))  # remplace 'home' par le nom de ta vue principale
        
        # Vérifie que la réponse est OK
        self.assertEqual(response.status_code, 200)
        
        # Vérifie qu’un VisitorEvent a été créé
        visitor_events = VisitorEvent.objects.filter(ip='127.0.0.1')
        self.assertTrue(visitor_events.exists())
        
        # Vérifie que le score initial pour cette IP est correct
        # (si ton middleware met à jour SuspiciousScore)
        score_entry = SuspiciousScore.objects.filter(ip='127.0.0.1').first()
        if score_entry:
            self.assertIsInstance(score_entry.score, int)

    def get_active_users():
        """
        Exemple simple : retourne un nombre d'utilisateurs actifs.
        À adapter selon ta logique (DB, cache, socket, etc.).
        """
        return 5
