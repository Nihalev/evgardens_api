from django.db import models


class Webhook(models.Model):
    name = models.CharField(max_length=100)
    url = models.URLField()
    secret = models.CharField(max_length=128)
    events = models.JSONField(default=list, blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)


class DiseasePestEntry(models.Model):
    plant = models.ForeignKey('Plants', on_delete=models.CASCADE, related_name='health_issues')
    kind = models.CharField(max_length=20, choices=[('disease', 'Disease'), ('pest', 'Pest')])
    name = models.CharField(max_length=160)
    severity = models.CharField(max_length=20, choices=[('low', 'Low'), ('medium', 'Medium'), ('high', 'High')])
    treatment = models.TextField(blank=True, default='')
    resolved = models.BooleanField(default=False)
    observed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-observed_at',)
