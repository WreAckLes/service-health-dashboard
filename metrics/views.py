from django.http import JsonResponse
from django.shortcuts import render
from .models import ServiceMetric


def dashboard(request):
    return render(request, 'metrics/dashboard.html')


def health(request):
    return JsonResponse({'status': 'ok'})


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
