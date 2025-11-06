from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver
from .models import SuspiciousScore, BlockedIP
from .notifications import notify_security_team
from django.utils import timezone
from datetime import timedelta


@receiver(user_login_failed)
def login_failed_handler(sender, credentials, request, **kwargs):
	ip = request.META.get('HTTP_X_FORWARDED_FOR', request.META.get('REMOTE_ADDR'))
	if ip and isinstance(ip, str) and ',' in ip:
		ip = ip.split(',')[0].strip()


	score_obj, _ = SuspiciousScore.objects.get_or_create(ip=ip)
	score_obj.score += 5
	score_obj.save()


	if score_obj.score >= 20:
		reason = 'Multiple failed login attempts'
		unblock_at = timezone.now() + timedelta(hours=6)
		BlockedIP.objects.update_or_create(ip=ip, defaults={'reason': reason, 'unblock_at': unblock_at})
		notify_security_team(ip=ip, reason=reason, score=score_obj.score)
		score_obj.score = 0
		score_obj.save()