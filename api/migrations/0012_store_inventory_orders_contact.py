from django.db import migrations, models
import django.db.models.deletion


SAMPLE_STOCK = {
    'Aloe Vera': 22,
    'Golden Pothos': 14,
    'Monstera Deliciosa': 8,
    'Peace Lily': 10,
    'Rubber Plant': 7,
    'Snake Plant': 12,
}


def seed_stock(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    for name, quantity in SAMPLE_STOCK.items():
        Plants.objects.filter(product_name=name).update(stock_quantity=quantity)


def clear_stock(apps, schema_editor):
    Plants = apps.get_model('api', 'Plants')
    Plants.objects.filter(product_name__in=SAMPLE_STOCK).update(stock_quantity=0)


class Migration(migrations.Migration):
    dependencies = [('api', '0011_plants_retail_price')]

    operations = [
        migrations.AddField(
            model_name='plants',
            name='stock_quantity',
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.CreateModel(
            name='StoreOrder',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('customer_name', models.CharField(max_length=150)),
                ('customer_email', models.EmailField(max_length=254)),
                ('customer_phone', models.CharField(max_length=30)),
                ('address', models.JSONField(default=dict)),
                ('items', models.JSONField(default=list)),
                ('total_amount', models.DecimalField(decimal_places=2, max_digits=10)),
                ('currency', models.CharField(default='INR', max_length=3)),
                ('status', models.CharField(default='payment_pending', max_length=24)),
                ('gateway_order_id', models.CharField(blank=True, default='', max_length=100)),
                ('gateway_payment_id', models.CharField(blank=True, default='', max_length=100)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ('-created_at',)},
        ),
        migrations.CreateModel(
            name='ContactInquiry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254)),
                ('subject', models.CharField(max_length=160)),
                ('message', models.TextField(max_length=5000)),
                ('status', models.CharField(default='new', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'ordering': ('-created_at',)},
        ),
        migrations.RunPython(seed_stock, clear_stock),
    ]
