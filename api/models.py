from django.db import models

# Create your models here.
class Plants(models.Model):
    product_name = models.CharField(max_length=200)
    product_image = models.TextField(blank=True, default='')
    category = models.CharField(max_length=100, default='Other')
    light_requirement = models.CharField(max_length=100, blank=True, default='')
    watering_frequency = models.CharField(max_length=100, blank=True, default='')
    description = models.TextField(blank=True, default='')
    next_watering_date = models.DateField(blank=True, null=True)
    last_watered_date = models.DateField(blank=True, null=True)
    next_fertilizing_date = models.DateField(blank=True, null=True)
    tags = models.JSONField(default=list, blank=True)
    inventory_status = models.CharField(max_length=20, default='owned')
    health_notes = models.TextField(blank=True, default='')
    collection = models.CharField(max_length=60, blank=True, default='')
    updated_at = models.DateTimeField(auto_now=True)
    public_share_token = models.CharField(max_length=64, blank=True, null=True, unique=True)
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    retail_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True, default='')
    supplier_url = models.URLField(blank=True, default='')
    wishlist_url = models.URLField(blank=True, default='')
    scientific_name = models.CharField(max_length=200, blank=True, default='')
    identification_confidence = models.FloatField(null=True, blank=True)


class HealthEntry(models.Model):
    plant = models.ForeignKey(Plants, on_delete=models.CASCADE, related_name='health_entries')
    author_email = models.EmailField(blank=True, default='')
    notes = models.TextField()
    photo_url = models.URLField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)


class AuditLog(models.Model):
    actor_id = models.CharField(max_length=100, blank=True, default='')
    actor_email = models.EmailField(blank=True, default='')
    action = models.CharField(max_length=30)
    entity_type = models.CharField(max_length=50, default='plant')
    entity_id = models.PositiveIntegerField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)
