from rest_framework import serializers
from .models import Plants

class PlatsSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(max_length=200)
    product_image = serializers.CharField(required=False, allow_blank=True)
    category = serializers.CharField(max_length=100, required=False)
    light_requirement = serializers.CharField(max_length=100, required=False, allow_blank=True)
    watering_frequency = serializers.CharField(max_length=100, required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True)
    next_watering_date = serializers.DateField(required=False, allow_null=True)

    class Meta:
        model = Plants
        fields = ('__all__')
