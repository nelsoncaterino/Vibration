from django.utils.deprecation import MiddlewareMixin
if ip == net:
return True
except Exception:
continue
return False




def get_client_ip(request):
xff = request.META.get('HTTP_X_FORWARDED_FOR')
if xff:
return xff.split(',')[0].strip()
return request.META.get('REMOTE_ADDR')




class SecurityMiddleware(MiddlewareMixin):
def process_request(self, request):
ip = get_client_ip(request)
if not ip:
return None


# Don't process trusted IPs
if ip_in_trusted(ip):
return None


# Check blocklist
blocked = BlockedIP.objects.filter(ip=ip).first()
if blocked and blocked.is_active():
return HttpResponseForbidden('Votre adresse IP est bloquée.')


# Log event (async logging can be added later)
try:
VisitorEvent.objects.create(
ip=ip,
path=request.path,
method=request.method,
user_agent=request.META.get('HTTP_USER_AGENT', ''),
meta={k: v for k, v in request.META.items() if k.startswith('HTTP_')}
)
except Exception:
# logging omitted to keep middleware robust
pass


# Update suspicious score
score_obj, _ = SuspiciousScore.objects.get_or_create(ip=ip)


# Decay logic: if last update > 30m, reset
if timezone.now() - score_obj.last_update > timedelta(minutes=30):
score_obj.score = 0


# Heuristics
ua = request.META.get('HTTP_USER_AGENT', '')
if not ua or ua.strip() == '':
score_obj.score += 3


# Rapid-fire requests: +1 per request, but can be refined
score_obj.score += 1


score_obj.save()


# Threshold reached
if score_obj.score >= SUSPICIOUS_THRESHOLD:
reason = f"Score {score_obj.score} >= {SUSPICIOUS_THRESHOLD}"
unblock_at = timezone.now() + timedelta(hours=1)
BlockedIP.objects.update_or_create(ip=ip, defaults={'reason': reason, 'unblock_at': unblock_at})
notify_security_team(ip=ip, reason=reason, score=score_obj.score)
score_obj.score = 0
score_obj.save()
return HttpResponseForbidden('IP bloquée temporairement pour activité suspecte.')


return None