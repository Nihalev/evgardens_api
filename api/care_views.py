from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from .audit import record_admin_action
from .authentication import SupabaseAuthentication
from .models import HealthEntry, Plants
from .serializers import HealthEntrySerializer
from .throttling import IpRateThrottle


class HealthEntryView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]

    def _admin(self, request):
        return getattr(request.user, 'is_admin', False)

    def get(self, request, plant_id):
        if not self._admin(request):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        entries = HealthEntry.objects.filter(plant_id=plant_id)
        return Response({'status': 'success', 'data': HealthEntrySerializer(entries, many=True).data})

    def post(self, request, plant_id):
        if not self._admin(request):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        plant = get_object_or_404(Plants, id=plant_id)
        serializer = HealthEntrySerializer(data={**request.data, 'plant': plant.id})
        if not serializer.is_valid():
            return Response({'status': 'error', 'data': serializer.errors}, status=400)
        entry = serializer.save(author_email=request.user.email)
        record_admin_action(request.user, 'health_note', plant, {'entry_id': entry.id})
        return Response({'status': 'success', 'data': HealthEntrySerializer(entry).data}, status=201)


class CareStatsView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]

    def get(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        plants = Plants.objects.all()
        categories = {}
        for plant in plants:
            category = plant.category or 'Other'
            categories[category] = categories.get(category, 0) + 1
        return Response({'status': 'success', 'data': {
            'total': plants.count(),
            'owned': plants.filter(inventory_status='owned').count(),
            'wishlist': plants.filter(inventory_status='wishlist').count(),
            'needs_watering': plants.filter(next_watering_date__isnull=False).count(),
            'needs_fertilizing': plants.filter(next_fertilizing_date__isnull=False).count(),
            'activity_count': HealthEntry.objects.count(),
            'category_breakdown': categories,
        }})
