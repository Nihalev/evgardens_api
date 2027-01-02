from django.db import models

# Create your models here.
class Plants(models.Model):
    product_name = models.CharField(max_length=200)
    product_image = models.TextField(blank=True, default='')
    product_type = models.CharField(max_length=30, default='Plants')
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
    compare_at_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_bestseller = models.BooleanField(default=False)
    stock_quantity = models.PositiveIntegerField(default=0)
    purchase_date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=100, blank=True, default='')
    supplier_url = models.URLField(blank=True, default='')
    wishlist_url = models.URLField(blank=True, default='')
    scientific_name = models.CharField(max_length=200, blank=True, default='')
    identification_confidence = models.FloatField(null=True, blank=True)
    rating = models.FloatField(default=4.7)
    reviews_count = models.PositiveIntegerField(default=0)


class StoreOrder(models.Model):
    customer_name = models.CharField(max_length=150)
    customer_email = models.EmailField()
    customer_phone = models.CharField(max_length=30)
    address = models.JSONField(default=dict)
    items = models.JSONField(default=list)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='INR')
    status = models.CharField(max_length=24, default='payment_pending')
    gateway_order_id = models.CharField(max_length=100, blank=True, default='')
    gateway_payment_id = models.CharField(max_length=100, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)


class ContactInquiry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField(max_length=5000)
    status = models.CharField(max_length=20, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created_at',)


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
