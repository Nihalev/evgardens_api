from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0007_plants_collection')]
    operations = [
        migrations.AddField(
            model_name='plants',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),
    ]
