from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0006_plant_care_inventory_health')]
    operations = [
        migrations.AddField(
            model_name='plants',
            name='collection',
            field=models.CharField(blank=True, default='', max_length=60),
        ),
    ]
