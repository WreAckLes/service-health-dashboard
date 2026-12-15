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
