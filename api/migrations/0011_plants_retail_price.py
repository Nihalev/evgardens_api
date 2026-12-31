from decimal import Decimal
from django.db import migrations, models


SAMPLE_RETAIL_PRICES_INR = {
    'Aloe Vera': Decimal('499.00'),
    'Golden Pothos': Decimal('599.00'),
    'Snake Plant': Decimal('799.00'),
    'Peace Lily': Decimal('699.00'),
    'Rubber Plant': Decimal('999.00'),
    'Monstera Deliciosa': Decimal('1299.00'),
}


def seed_sample_prices(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    for name, price in SAMPLE_RETAIL_PRICES_INR.items():
        Plants.objects.filter(product_name=name, retail_price__isnull=True).update(retail_price=price)


def clear_sample_prices(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    Plants.objects.filter(product_name__in=SAMPLE_RETAIL_PRICES_INR).update(retail_price=None)


class Migration(migrations.Migration):
    dependencies = [('api', '0010_webhooks_disease_pest')]

    operations = [
        migrations.AddField(
            model_name='plants',
            name='retail_price',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
        ),
        migrations.RunPython(seed_sample_prices, clear_sample_prices),
    ]
