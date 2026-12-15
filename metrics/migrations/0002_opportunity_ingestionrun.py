from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('metrics', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='IngestionRun',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('source', models.CharField(max_length=200)),
                ('status', models.CharField(choices=[('running', 'Running'), ('succeeded', 'Succeeded'), ('failed', 'Failed')], default='running', max_length=20)),
                ('records_read', models.PositiveIntegerField(default=0)),
                ('records_created', models.PositiveIntegerField(default=0)),
                ('records_updated', models.PositiveIntegerField(default=0)),
                ('error_message', models.TextField(blank=True)),
                ('started_at', models.DateTimeField(auto_now_add=True)),
                ('finished_at', models.DateTimeField(blank=True, null=True)),
            ],
            options={'ordering': ['-started_at']},
        ),
        migrations.CreateModel(
            name='Opportunity',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('source_id', models.CharField(max_length=160, unique=True)),
                ('title', models.CharField(max_length=200)),
                ('organization', models.CharField(max_length=160)),
                ('kind', models.CharField(max_length=80)),
                ('location', models.CharField(max_length=120)),
                ('work_mode', models.CharField(max_length=40)),
                ('description', models.TextField()),
                ('required_skills', models.JSONField(default=list)),
                ('source_name', models.CharField(max_length=160)),
                ('source_url', models.URLField(max_length=500)),
                ('closes_at', models.DateTimeField(blank=True, null=True)),
                ('is_demo', models.BooleanField(default=False)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={'ordering': ['closes_at', 'title']},
        ),
    ]
