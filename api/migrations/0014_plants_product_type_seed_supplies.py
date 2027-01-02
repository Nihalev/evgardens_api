from decimal import Decimal
from django.db import migrations, models


SAMPLE_SUPPLIES = [
    # name, product_type, category, description, retail, compare_at, stock, bestseller, tags
    ('Terracotta Herb Planter', 'Pots', 'Terracotta Pots', 'Breathable clay planter for herbs and small greens.', Decimal('349.00'), Decimal('449.00'), 25, True, ['balcony']),
    ('Glazed Ceramic Planter', 'Pots', 'Ceramic Pots', 'Glazed ceramic planter with drainage for indoor plants.', Decimal('599.00'), Decimal('799.00'), 18, False, ['indoor']),
    ('All-Purpose Potting Mix 5L', 'Soils', 'Potting Soil', 'Ready-to-use mix for potted indoor and balcony plants.', Decimal('249.00'), Decimal('329.00'), 40, True, ['beginner']),
    ('Organic Leaf Feed 250ml', 'Fertilisers', 'Plant Food', 'Gentle liquid feed for leafy houseplants.', Decimal('299.00'), Decimal('399.00'), 30, False, ['leafy']),
    ('Basil Seeds (50 seeds)', 'Seeds', 'Herb Seeds', 'Easy-to-grow herb seeds for kitchen pots.', Decimal('99.00'), Decimal('149.00'), 60, True, ['kitchen', 'beginner']),
    ('Marigold Flower Seeds', 'Seeds', 'Flower Seeds', 'Bright flower seeds for pots and borders.', Decimal('129.00'), Decimal('179.00'), 45, False, ['flowers']),
    ('Hand Trowel and Fork Set', 'Garden Tools', 'Hand Tools', 'Sturdy hand tools for potting and repotting.', Decimal('449.00'), Decimal('599.00'), 20, False, ['potting']),
    ('Mist Spray Bottle 500ml', 'Watering Solutions', 'Spray Bottles', 'Fine-mist sprayer for humidity-loving plants.', Decimal('249.00'), Decimal('349.00'), 35, False, ['mist']),
    ('Neem Leaf Spray 250ml', 'Pest Control', 'Organic Care', 'Cold-pressed neem spray for routine leaf care.', Decimal('279.00'), Decimal('379.00'), 28, False, ['organic']),
    ('Macrame Plant Hanger', 'Gardening Decor', 'Plant Hangers', 'Hand-knotted hanger for trailing plants.', Decimal('399.00'), Decimal('549.00'), 15, False, ['hanging']),
]


def seed_supplies(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    for name, product_type, category, description, retail, compare_at, stock, bestseller, tags in SAMPLE_SUPPLIES:
        if not Plants.objects.filter(product_name=name).exists():
            Plants.objects.create(
                product_name=name,
                product_image='',
                product_type=product_type,
                category=category,
                description=description,
                retail_price=retail,
                compare_at_price=compare_at,
                is_bestseller=bestseller,
                stock_quantity=stock,
                inventory_status='available',
                tags=tags,
            )


def remove_supplies(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    Plants.objects.filter(product_name__in=[item[0] for item in SAMPLE_SUPPLIES]).delete()


class Migration(migrations.Migration):
    dependencies = [('api', '0013_plants_compare_price_bestseller')]

    operations = [
        migrations.AddField(
            model_name='plants',
            name='product_type',
            field=models.CharField(default='Plants', max_length=30),
        ),
        migrations.RunPython(seed_supplies, remove_supplies),
    ]
