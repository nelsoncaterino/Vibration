from django.db import models
from django.utils.text import slugify
from django.utils import timezone

# =========================
# Modèle pour les lecteurs
# =========================
class Player(models.Model):
    name = models.CharField(max_length=200)
    stream_url = models.URLField()
    cover_image = models.ImageField(upload_to='players/covers/', blank=True, null=True)
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True)
    current_title = models.CharField(max_length=200, blank=True)
    current_artist = models.CharField(max_length=200, blank=True)
    last_updated = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        """Auto-génère le slug et la date de mise à jour si absent"""
        if not self.slug:
            self.slug = slugify(self.name)
        if not self.last_updated:
            self.last_updated = timezone.now()
        super().save(*args, **kwargs)

# =========================
# Modèle pour les visiteurs
# =========================
class VisitorEvent(models.Model):
    ip = models.GenericIPAddressField()
    path = models.CharField(max_length=500)
    method = models.CharField(max_length=10)
    user_agent = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    meta = models.JSONField(blank=True, null=True)

    class Meta:
        indexes = [models.Index(fields=['ip', 'timestamp'])]

    def __str__(self):
        return f"{self.ip} @ {self.timestamp} {self.path}"

# =========================
# Modèle pour IP bloquées
# =========================
class BlockedIP(models.Model):
    ip = models.GenericIPAddressField(unique=True)
    reason = models.CharField(max_length=255)
    blocked_at = models.DateTimeField(auto_now_add=True)
    unblock_at = models.DateTimeField(blank=True, null=True)  # None = permanent

    def is_active(self):
        if self.unblock_at is None:
            return True
        return timezone.now() < self.unblock_at

    def unblock(self):
        self.delete()

    def __str__(self):
        return f"{self.ip} blocked ({self.reason})"

# =========================
# Modèle pour score suspect
# =========================
class SuspiciousScore(models.Model):
    ip = models.GenericIPAddressField(unique=True)
    score = models.IntegerField(default=0)
    last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.ip} : {self.score}"

# =========================
# Modèle pour métriques GA4
# =========================
class GA4Metric(models.Model):
    name = models.CharField(max_length=200, help_text="Nom de la métrique (ex: active_users)")
    value = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}: {self.value}"


class Podcast(models.Model):
    title = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='podcast_logos/')

    def __str__(self):
        return self.title

class Episode(models.Model):
    podcast = models.ForeignKey(Podcast, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    episode_number = models.IntegerField()

    def __str__(self):
        return f"{self.podcast.title} - Episode {self.episode_number}"

class RadioStation(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    stream_url = models.URLField()
    logo = models.URLField(blank=True, null=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
