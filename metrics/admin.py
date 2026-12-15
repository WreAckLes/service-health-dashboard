from django.contrib import admin
from .models import ServiceMetric

@admin.register(ServiceMetric)
class ServiceMetricAdmin(admin.ModelAdmin):
    list_display = ('service', 'recorded_at', 'request_count', 'error_count', 'latency_ms')
    list_filter = ('service',)
    ordering = ('-recorded_at',)
