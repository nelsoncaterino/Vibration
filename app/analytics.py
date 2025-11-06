from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import DateRange, Metric, RunReportRequest
from google.oauth2 import service_account
from django.conf import settings

# Clé et Property ID depuis settings.py
KEY_FILE = settings.GA4_KEY_FILE  # chemin vers JSON
PROPERTY_ID = settings.GA4_PROPERTY_ID  # ID GA4

def get_active_users():
    """Retourne le nombre d'utilisateurs actifs sur les 7 derniers jours"""
    credentials = service_account.Credentials.from_service_account_file(KEY_FILE)
    client = BetaAnalyticsDataClient(credentials=credentials)

    request = RunReportRequest(
        property=f"properties/{PROPERTY_ID}",
        date_ranges=[DateRange(start_date="7daysAgo", end_date="today")],
        metrics=[Metric(name="activeUsers")],
    )

    response = client.run_report(request)

    # Retourne la valeur (0 si pas de résultat)
    if response.rows:
        return int(response.rows[0].metric_values[0].value)
    return 0
