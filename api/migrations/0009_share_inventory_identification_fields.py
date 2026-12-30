from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('api', '0008_plants_updated_at')]

    operations = [
        migrations.AddField(model_name='plants', name='public_share_token', field=models.CharField(blank=True, max_length=64, null=True, unique=True)),
        migrations.AddField(model_name='plants', name='purchase_price', field=models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True)),
        migrations.AddField(model_name='plants', name='purchase_date', field=models.DateField(blank=True, null=True)),
        migrations.AddField(model_name='plants', name='location', field=models.CharField(blank=True, default='', max_length=100)),
        migrations.AddField(model_name='plants', name='supplier_url', field=models.URLField(blank=True, default='')),
        migrations.AddField(model_name='plants', name='wishlist_url', field=models.URLField(blank=True, default='')),
        migrations.AddField(model_name='plants', name='scientific_name', field=models.CharField(blank=True, default='', max_length=200)),
        migrations.AddField(model_name='plants', name='identification_confidence', field=models.FloatField(blank=True, null=True)),
    ]
