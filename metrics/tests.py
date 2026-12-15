import io
import tempfile
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase
from .models import IngestionRun, Opportunity, ServiceMetric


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


class OpportunityIngestionTests(TestCase):
    header = 'source_id,title,organization,kind,location,work_mode,description,required_skills,source_name,source_url,closes_at,is_demo\n'

    def write_csv(self, content):
        file = tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='', suffix='.csv', delete=False)
        self.addCleanup(Path(file.name).unlink, missing_ok=True)
        file.write(content)
        file.close()
        return Path(file.name)

    def test_import_upserts_and_exposes_provenance(self):
        row = 'role-1,Graduate Analyst,Sample Co,Graduate programme,Johannesburg,Hybrid,Sample role,SQL|Excel,Official feed,https://example.org/role-1,2027-01-30T23:59:00+02:00,false\n'
        path = self.write_csv(self.header + row)

        call_command('ingest_opportunities', path, stdout=io.StringIO())
        call_command('ingest_opportunities', path, stdout=io.StringIO())

        self.assertEqual(Opportunity.objects.count(), 1)
        latest_run = IngestionRun.objects.first()
        self.assertEqual(latest_run.status, 'succeeded')
        self.assertEqual(latest_run.records_created, 0)
        self.assertEqual(latest_run.records_updated, 1)
        self.assertEqual(IngestionRun.objects.last().records_created, 1)
        payload = self.client.get('/api/opportunities/').json()
        self.assertEqual(payload['results'][0]['source_name'], 'Official feed')
        self.assertEqual(payload['results'][0]['required_skills'], ['SQL', 'Excel'])
        self.assertEqual(self.client.get('/api/feed-health/').json()['status'], 'healthy')

    def test_invalid_source_url_rolls_back_and_records_failed_run(self):
        row = 'role-1,Graduate Analyst,Sample Co,Graduate programme,Johannesburg,Hybrid,Sample role,SQL,Official feed,javascript:alert(1),,false\n'
        path = self.write_csv(self.header + row)

        with self.assertRaises(CommandError):
            call_command('ingest_opportunities', path, stdout=io.StringIO())

        self.assertEqual(Opportunity.objects.count(), 0)
        run = IngestionRun.objects.first()
        self.assertEqual(run.status, 'failed')
        self.assertIn('HTTP(S)', run.error_message)
        self.assertEqual(self.client.get('/api/feed-health/').json()['status'], 'failed')


class ApiCorsTests(TestCase):
    def test_allowed_frontend_origin_can_read_api(self):
        response = self.client.get('/api/opportunities/', HTTP_ORIGIN='http://localhost:5174')
        self.assertEqual(response['Access-Control-Allow-Origin'], 'http://localhost:5174')

    def test_unlisted_origin_is_not_granted_access(self):
        response = self.client.get('/api/opportunities/', HTTP_ORIGIN='https://untrusted.example')
        self.assertNotIn('Access-Control-Allow-Origin', response)

    def test_preflight_is_limited_to_read_only_api_methods(self):
        response = self.client.options(
            '/api/opportunities/',
            HTTP_ORIGIN='http://localhost:5174',
            HTTP_ACCESS_CONTROL_REQUEST_METHOD='GET',
        )
        self.assertEqual(response.status_code, 204)
        self.assertEqual(response['Access-Control-Allow-Methods'], 'GET, OPTIONS')
