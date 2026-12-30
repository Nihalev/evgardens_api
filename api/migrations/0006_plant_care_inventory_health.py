from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0005_auditlog')]
    operations = [
        migrations.AddField(model_name='plants', name='health_notes', field=models.TextField(blank=True, default='')),
        migrations.AddField(model_name='plants', name='inventory_status', field=models.CharField(default='owned', max_length=20)),
        migrations.AddField(model_name='plants', name='last_watered_date', field=models.DateField(blank=True, null=True)),
        migrations.AddField(model_name='plants', name='next_fertilizing_date', field=models.DateField(blank=True, null=True)),
        migrations.AddField(model_name='plants', name='tags', field=models.JSONField(blank=True, default=list)),
        migrations.CreateModel(
            name='HealthEntry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('author_email', models.EmailField(blank=True, default='', max_length=254)),
                ('notes', models.TextField()),
                ('photo_url', models.URLField(blank=True, default='')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('plant', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='health_entries', to='api.plants')),
            ],
            options={'ordering': ('-created_at',)},
        ),
    ]
