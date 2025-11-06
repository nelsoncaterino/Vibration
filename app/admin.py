from django.contrib import admin
from django.utils import timezone
from .models import VisitorEvent, BlockedIP, SuspiciousScore, GA4Metric

# =========================
# VisitorEvent
# =========================
@admin.register(VisitorEvent)
class VisitorEventAdmin(admin.ModelAdmin):
    list_display = ("ip", "path", "timestamp")
    search_fields = ("ip", "path")
    list_filter = ("ip",)


# =========================
# BlockedIP
# =========================
@admin.register(BlockedIP)
class BlockedIPAdmin(admin.ModelAdmin):
    list_display = ("ip", "reason", "blocked_at", "unblock_at")
    actions = ["unblock_selected"]

    def unblock_selected(self, request, queryset):
        """Supprime les IP sélectionnées"""
        queryset.delete()
    unblock_selected.short_description = "Débloquer les IP sélectionnées"


# =========================
# SuspiciousScore
# =========================
@admin.register(SuspiciousScore)
class SuspiciousScoreAdmin(admin.ModelAdmin):
    list_display = ("ip", "score", "last_update")
    search_fields = ("ip",)


# =========================
# GA4Metric Dashboard
# =========================
@admin.register(GA4Metric)
class GA4MetricAdmin(admin.ModelAdmin):
    list_display = ("name", "value", "last_updated")
    readonly_fields = ("last_updated",)

    change_list_template = "admin/ga4_dashboard.html"

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}

        # Ajout de la date actuelle
        extra_context['now'] = timezone.now()

        # Récupération de toutes les métriques GA4
        metrics = GA4Metric.objects.all()
        extra_context['ga4_metrics'] = metrics

        return super().changelist_view(request, extra_context=extra_context)
