from django.contrib import admin
from .models import IngestionRun, Opportunity, ServiceMetric

@admin.register(ServiceMetric)
class ServiceMetricAdmin(admin.ModelAdmin):
    list_display = ('service', 'recorded_at', 'request_count', 'error_count', 'latency_ms')
    list_filter = ('service',)
    ordering = ('-recorded_at',)


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'kind', 'source_name', 'is_demo', 'updated_at')
    list_filter = ('kind', 'is_demo', 'source_name')
    search_fields = ('title', 'organization', 'location')


@admin.register(IngestionRun)
class IngestionRunAdmin(admin.ModelAdmin):
    list_display = ('source', 'status', 'records_read', 'records_created', 'records_updated', 'started_at')
    list_filter = ('status',)
    readonly_fields = ('started_at', 'finished_at')
