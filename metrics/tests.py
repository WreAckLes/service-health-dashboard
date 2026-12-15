from django.test import TestCase
from .models import ServiceMetric


class DashboardTests(TestCase):
    def test_dashboard_renders(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Service health')

    def test_health_endpoint_returns_ok(self):
        response = self.client.get('/health/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'ok'})


class MetricsEndpointTests(TestCase):
    def test_metrics_exposes_derived_status(self):
        ServiceMetric.objects.create(
            service='search',
            recorded_at='2026-12-15T10:00:00Z',
            request_count=100,
            error_count=8,
            latency_ms=300,
        )
        response = self.client.get('/api/metrics/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['results'][0]['status'], 'degraded')
