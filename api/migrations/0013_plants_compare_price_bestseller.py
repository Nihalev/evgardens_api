from decimal import Decimal
from django.db import migrations, models


SAMPLE_COMPARE_PRICES = {
    'Aloe Vera': Decimal('599.00'),
    'Golden Pothos': Decimal('699.00'),
    'Monstera Deliciosa': Decimal('1499.00'),
    'Peace Lily': Decimal('799.00'),
    'Rubber Plant': Decimal('1199.00'),
    'Snake Plant': Decimal('999.00'),
}

SAMPLE_BESTSELLERS = {'Monstera Deliciosa', 'Snake Plant', 'Aloe Vera'}


def seed_storefront_fields(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    for name, compare_price in SAMPLE_COMPARE_PRICES.items():
        Plants.objects.filter(product_name=name, compare_at_price__isnull=True).update(compare_at_price=compare_price)
    Plants.objects.filter(product_name__in=SAMPLE_BESTSELLERS).update(is_bestseller=True)


def clear_storefront_fields(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    Plants.objects.filter(product_name__in=SAMPLE_COMPARE_PRICES).update(compare_at_price=None)
    Plants.objects.filter(product_name__in=SAMPLE_BESTSELLERS).update(is_bestseller=False)


class Migration(migrations.Migration):
    dependencies = [('api', '0012_store_inventory_orders_contact')]

    operations = [
        migrations.AddField(
            model_name='plants',
            name='compare_at_price',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
        ),
        migrations.AddField(
            model_name='plants',
            name='is_bestseller',
            field=models.BooleanField(default=False),
        ),
        migrations.RunPython(seed_storefront_fields, clear_storefront_fields),
    ]
