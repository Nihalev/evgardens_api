from django.db import models


class Plants(models.Model):
    product_name = models.CharField(max_length=200)
    product_image = models.TextField()