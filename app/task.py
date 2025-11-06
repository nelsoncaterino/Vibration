from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


# Twilio for WhatsApp
from twilio.rest import Client as TwilioClient


# PyFCM for push notifications
from pyfcm import FCMNotification


@shared_task
def send_email_task(subject, message, recipients):
send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, recipients, fail_silently=False)


@shared_task
def send_whatsapp_task(body, to_number):
client = TwilioClient(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
from_whatsapp = f"whatsapp:{settings.TWILIO_WHATSAPP_FROM}"
to_whatsapp = f"whatsapp:{to_number}"
client.messages.create(body=body, from_=from_whatsapp, to=to_whatsapp)


@shared_task
def send_push_task(title, body, registration_ids):
push_service = FCMNotification(api_key=settings.FCM_SERVER_KEY)
return push_service.notify_multiple_devices(registration_ids=registration_ids, message_title=title, message_body=body)