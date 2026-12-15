from django.db import models

class ServiceMetric(models.Model):
    service = models.CharField(max_length=120)
    recorded_at = models.DateTimeField()
    request_count = models.PositiveIntegerField()
    error_count = models.PositiveIntegerField()
    latency_ms = models.PositiveIntegerField()

    class Meta:
        ordering = ['-recorded_at']
        constraints = [
            models.UniqueConstraint(fields=['service', 'recorded_at'], name='unique_service_metric_timestamp'),
        ]

    def __str__(self):
        return f'{self.service} @ {self.recorded_at.isoformat()}'


class Opportunity(models.Model):
    source_id = models.CharField(max_length=160, unique=True)
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=160)
    kind = models.CharField(max_length=80)
    location = models.CharField(max_length=120)
    work_mode = models.CharField(max_length=40)
    description = models.TextField()
    required_skills = models.JSONField(default=list)
    source_name = models.CharField(max_length=160)
    source_url = models.URLField(max_length=500)
    closes_at = models.DateTimeField(null=True, blank=True)
    is_demo = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['closes_at', 'title']

    def __str__(self):
        return f'{self.title} — {self.organization}'


class IngestionRun(models.Model):
    STATUS_CHOICES = [
        ('running', 'Running'),
        ('succeeded', 'Succeeded'),
        ('failed', 'Failed'),
    ]

    source = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='running')
    records_read = models.PositiveIntegerField(default=0)
    records_created = models.PositiveIntegerField(default=0)
    records_updated = models.PositiveIntegerField(default=0)
    error_message = models.TextField(blank=True)
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-started_at']

    def __str__(self):
        return f'{self.source} — {self.status}'
