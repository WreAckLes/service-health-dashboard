import csv
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from metrics.models import IngestionRun, Opportunity

REQUIRED_COLUMNS = {
    'source_id',
    'title',
    'organization',
    'kind',
    'location',
    'work_mode',
    'description',
    'required_skills',
    'source_name',
    'source_url',
    'closes_at',
    'is_demo',
}


class Command(BaseCommand):
    help = 'Validate and upsert provenance-aware opportunities from a CSV file.'

    def add_arguments(self, parser):
        parser.add_argument('csv_path', type=Path)

    def handle(self, *args, **options):
        csv_path = options['csv_path']
        run = IngestionRun.objects.create(source=csv_path.name)
        records_read = created = updated = 0

        try:
            with csv_path.open(newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                if reader.fieldnames is None or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
                    missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
                    raise CommandError(f'CSV is missing required columns: {", ".join(sorted(missing))}')

                with transaction.atomic():
                    for line_number, row in enumerate(reader, start=2):
                        records_read += 1
                        opportunity = self.parse_row(row, line_number)
                        _, was_created = Opportunity.objects.update_or_create(
                            source_id=opportunity['source_id'],
                            defaults=opportunity,
                        )
                        if was_created:
                            created += 1
                        else:
                            updated += 1
        except (OSError, UnicodeDecodeError, csv.Error) as error:
            self.fail_run(run, str(error), records_read)
            raise CommandError(f'Could not read {csv_path}: {error}') from error
        except CommandError as error:
            self.fail_run(run, str(error), records_read)
            raise

        run.status = 'succeeded'
        run.records_read = records_read
        run.records_created = created
        run.records_updated = updated
        run.finished_at = timezone.now()
        run.save(update_fields=['status', 'records_read', 'records_created', 'records_updated', 'finished_at'])
        self.stdout.write(self.style.SUCCESS(
            f'Imported {records_read} row(s): {created} created, {updated} updated.'
        ))

    @staticmethod
    def parse_row(row, line_number):
        required_text = ('source_id', 'title', 'organization', 'kind', 'location', 'work_mode', 'source_name', 'source_url')
        values = {key: (row.get(key) or '').strip() for key in required_text}
        if any(not value for value in values.values()):
            raise CommandError(f'Required text field is empty on CSV line {line_number}.')

        try:
            parsed_url = urlsplit(values['source_url'])
        except ValueError as error:
            raise CommandError(f'Invalid source URL on CSV line {line_number}.') from error
        if parsed_url.scheme not in {'http', 'https'} or not parsed_url.netloc:
            raise CommandError(f'Source URL must be an absolute HTTP(S) URL on CSV line {line_number}.')

        is_demo_value = (row.get('is_demo') or '').strip().lower()
        if is_demo_value not in {'true', 'false'}:
            raise CommandError(f'is_demo must be true or false on CSV line {line_number}.')

        closes_at_value = (row.get('closes_at') or '').strip()
        closes_at = None
        if closes_at_value:
            try:
                closes_at = datetime.fromisoformat(closes_at_value.replace('Z', '+00:00'))
            except ValueError as error:
                raise CommandError(f'Invalid closing timestamp on CSV line {line_number}.') from error
            if timezone.is_naive(closes_at):
                raise CommandError(f'Closing timestamp must include a timezone on CSV line {line_number}.')

        skills = [skill.strip() for skill in (row.get('required_skills') or '').split('|') if skill.strip()]
        return {
            **values,
            'description': (row.get('description') or '').strip(),
            'required_skills': list(dict.fromkeys(skills)),
            'closes_at': closes_at,
            'is_demo': is_demo_value == 'true',
        }

    @staticmethod
    def fail_run(run, message, records_read):
        run.status = 'failed'
        run.records_read = records_read
        run.error_message = message
        run.finished_at = timezone.now()
        run.save(update_fields=['status', 'records_read', 'error_message', 'finished_at'])
