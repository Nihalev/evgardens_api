from rest_framework import serializers
from .models import AuditLog, HealthEntry, Plants

class PlatsSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(max_length=200)
    product_image = serializers.CharField(required=False, allow_blank=True)
    product_type = serializers.ChoiceField(
        choices=['Plants', 'Pots', 'Soils', 'Fertilisers', 'Seeds', 'Garden Tools', 'Watering Solutions', 'Pest Control', 'Gardening Decor'],
        required=False,
    )
    category = serializers.CharField(max_length=100, required=False)
    light_requirement = serializers.CharField(max_length=100, required=False, allow_blank=True)
    watering_frequency = serializers.CharField(max_length=100, required=False, allow_blank=True)
    description = serializers.CharField(required=False, allow_blank=True)
    next_watering_date = serializers.DateField(required=False, allow_null=True)
    last_watered_date = serializers.DateField(required=False, allow_null=True)
    next_fertilizing_date = serializers.DateField(required=False, allow_null=True)
    tags = serializers.ListField(child=serializers.CharField(max_length=40), required=False)
    inventory_status = serializers.ChoiceField(choices=['owned', 'wishlist', 'available', 'archived'], required=False)
    health_notes = serializers.CharField(required=False, allow_blank=True)
    collection = serializers.CharField(max_length=60, required=False, allow_blank=True)
    public_share_token = serializers.CharField(max_length=64, required=False, allow_blank=True)
    purchase_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False, allow_null=True)
    retail_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False, allow_null=True)
    compare_at_price = serializers.DecimalField(max_digits=10, decimal_places=2, required=False, allow_null=True)
    is_bestseller = serializers.BooleanField(required=False)
    stock_quantity = serializers.IntegerField(min_value=0, required=False)
    purchase_date = serializers.DateField(required=False, allow_null=True)
    location = serializers.CharField(max_length=100, required=False, allow_blank=True)
    supplier_url = serializers.URLField(required=False, allow_blank=True)
    wishlist_url = serializers.URLField(required=False, allow_blank=True)
    scientific_name = serializers.CharField(max_length=200, required=False, allow_blank=True)
    identification_confidence = serializers.FloatField(required=False, allow_null=True)
    rating = serializers.FloatField(required=False)
    reviews_count = serializers.IntegerField(min_value=0, required=False)

    class Meta:
        model = Plants
        fields = ('__all__')
        read_only_fields = ('updated_at',)


class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = ('id', 'actor_id', 'actor_email', 'action', 'entity_type', 'entity_id', 'metadata', 'created_at')


class HealthEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthEntry
        fields = ('id', 'plant', 'author_email', 'notes', 'photo_url', 'created_at')
        read_only_fields = ('author_email',)
