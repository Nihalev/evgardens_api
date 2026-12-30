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
