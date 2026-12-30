from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ('api', '0003_plants_next_watering_date'),
    ]

    operations = [
        migrations.AlterField(
            model_name='plants',
            name='product_image',
            field=models.TextField(blank=True, default=''),
        ),
    ]
