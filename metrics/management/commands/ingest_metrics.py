import csv
from datetime import datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from metrics.models import ServiceMetric

REQUIRED_COLUMNS = {'service', 'recorded_at', 'request_count', 'error_count', 'latency_ms'}


class Command(BaseCommand):
    help = 'Validate and upsert service metrics from a CSV file.'

    def add_arguments(self, parser):
        parser.add_argument('csv_path', type=Path)

    def handle(self, *args, **options):
        csv_path = options['csv_path']
        try:
            with csv_path.open(newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                if reader.fieldnames is None or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
                    raise CommandError(f'CSV must include columns: {", ".join(sorted(REQUIRED_COLUMNS))}')
                imported = 0
                for line_number, row in enumerate(reader, start=2):
                    try:
                        service = row['service'].strip()
                        recorded_at = datetime.fromisoformat(row['recorded_at'].strip().replace('Z', '+00:00'))
                        request_count = int(row['request_count'])
                        error_count = int(row['error_count'])
                        latency_ms = int(row['latency_ms'])
                    except (AttributeError, TypeError, ValueError) as error:
                        raise CommandError(f'Invalid value on CSV line {line_number}: {error}') from error
                    if not service:
                        raise CommandError(f'Service is required on CSV line {line_number}.')
                    if timezone.is_naive(recorded_at):
                        raise CommandError(f'Timestamp must include a timezone on CSV line {line_number}.')
                    if min(request_count, error_count, latency_ms) < 0 or error_count > request_count:
                        raise CommandError(f'Counts and latency are invalid on CSV line {line_number}.')
                    ServiceMetric.objects.update_or_create(
                        service=service,
                        recorded_at=recorded_at,
                        defaults={
                            'request_count': request_count,
                            'error_count': error_count,
                            'latency_ms': latency_ms,
                        },
                    )
                    imported += 1
        except OSError as error:
            raise CommandError(f'Could not read {csv_path}: {error}') from error
        self.stdout.write(self.style.SUCCESS(f'Imported {imported} metric row(s).'))
