from django.conf import settings
from django.core.mail import send_mail
from .tasks import send_email_task, send_whatsapp_task, send_push_task




def _format_payload(ip, reason, score, extra=None):
subject = f"[SECURITY] Intrusion détectée {ip}"
body = f"IP: {ip}\nRaison: {reason}\nScore: {score}\nExtra: {extra or {}}"
return subject, body




def notify_security_team(ip, reason, score, extra=None):
subject, body = _format_payload(ip, reason, score, extra)


recipients = getattr(settings, 'SECURITY_TEAM_EMAILS', [])
if recipients:
send_email_task.delay(subject, body, recipients)


wa_numbers = getattr(settings, 'SECURITY_WHATSAPP_NUMBERS', [])
for num in wa_numbers:
send_whatsapp_task.delay(body, num)


registration_ids = getattr(settings, 'SECURITY_PUSH_TOKENS', [])
if registration_ids:
send_push_task.delay(subject, body, registration_ids)