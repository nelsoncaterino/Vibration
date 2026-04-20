import os
from celery import Celery
from celery.schedules import crontab

# 1. Indiquer à Celery où trouver les réglages de Django
# Remplace 'ton_projet' par le nom du dossier qui contient settings.py
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ton_projet.settings')

app = Celery('ton_projet')

# 2. Charger la config depuis le fichier settings.py
# (Cherche toutes les variables commençant par CELERY_)
app.config_from_object('django.conf:settings', namespace='CELERY')

# 3. Découvrir automatiquement les fichiers tasks.py dans tes applications
app.autodiscover_tasks()

# 4. Le Planning (Beat Schedule)
app.conf.beat_schedule = {
    'envoi-top-50-mensuel': {
        # IMPORTANT : Chemin exact vers la fonction décorée @shared_task
        # Syntaxe : 'nom_de_ton_app.tasks.nom_de_la_fonction'
        'task': 'ton_app.tasks.task_envoyer_top_50',

        # Exécution : Le 1er jour de chaque mois (day_of_month='1') à minuit (hour=0, minute=0)
        'schedule': crontab(day_of_month='1', hour=0, minute=0),
    },
}
