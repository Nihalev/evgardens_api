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
