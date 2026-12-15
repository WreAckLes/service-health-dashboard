import django.db.models.deletion
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='ServiceMetric',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('service', models.CharField(max_length=120)),
                ('recorded_at', models.DateTimeField()),
                ('request_count', models.PositiveIntegerField()),
                ('error_count', models.PositiveIntegerField()),
                ('latency_ms', models.PositiveIntegerField()),
            ],
            options={'ordering': ['-recorded_at']},
        ),
        migrations.AddConstraint(
            model_name='servicemetric',
            constraint=models.UniqueConstraint(fields=('service', 'recorded_at'), name='unique_service_metric_timestamp'),
        ),
    ]
