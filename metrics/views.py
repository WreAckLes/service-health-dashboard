from datetime import timedelta

from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_GET
from .models import IngestionRun, Opportunity, ServiceMetric


def dashboard(request):
    return render(request, 'metrics/dashboard.html')


@require_GET
def health(request):
    return JsonResponse({'status': 'ok'})


@require_GET
def metrics(request):
    records = list(ServiceMetric.objects.all()[:100])
    payload = []
    for record in records:
        error_rate = record.error_count / record.request_count if record.request_count else 0
        payload.append({
            'service': record.service,
            'recorded_at': record.recorded_at.isoformat(),
            'request_count': record.request_count,
            'error_count': record.error_count,
            'error_rate': round(error_rate, 4),
            'latency_ms': record.latency_ms,
            'status': 'degraded' if error_rate >= 0.05 or record.latency_ms >= 500 else 'healthy',
        })
    return JsonResponse({'count': len(payload), 'results': payload})


@require_GET
def opportunities(request):
    records = Opportunity.objects.all()
    payload = [{
        'id': record.source_id,
        'title': record.title,
        'organization': record.organization,
        'type': record.kind,
        'location': record.location,
        'mode': record.work_mode,
        'description': record.description,
        'required_skills': record.required_skills,
        'source_name': record.source_name,
        'source_url': record.source_url,
        'closes_at': record.closes_at.isoformat() if record.closes_at else None,
        'updated_at': record.updated_at.isoformat(),
        'is_demo': record.is_demo,
    } for record in records]
    latest = IngestionRun.objects.filter(status='succeeded').first()
    return JsonResponse({
        'count': len(payload),
        'updated_at': latest.finished_at.isoformat() if latest and latest.finished_at else None,
        'results': payload,
    })


@require_GET
def ingestions(request):
    runs = list(IngestionRun.objects.all()[:20])
    return JsonResponse({
        'count': len(runs),
        'results': [{
            'source': run.source,
            'status': run.status,
            'records_read': run.records_read,
            'records_created': run.records_created,
            'records_updated': run.records_updated,
            'error_message': run.error_message,
            'started_at': run.started_at.isoformat(),
            'finished_at': run.finished_at.isoformat() if run.finished_at else None,
        } for run in runs],
    })


@require_GET
def feed_health(request):
    latest_run = IngestionRun.objects.first()
    latest_success = IngestionRun.objects.filter(status='succeeded').first()
    stale_after = timedelta(days=7)
    stale = not latest_success or not latest_success.finished_at or timezone.now() - latest_success.finished_at > stale_after
    status = 'failed' if latest_run and latest_run.status == 'failed' else 'stale' if stale else 'healthy'
    return JsonResponse({
        'status': status,
        'opportunity_count': Opportunity.objects.count(),
        'latest_run_status': latest_run.status if latest_run else None,
        'latest_run_at': latest_run.started_at.isoformat() if latest_run else None,
        'latest_success_at': latest_success.finished_at.isoformat() if latest_success and latest_success.finished_at else None,
    })
