import secrets

import requests
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.parsers import MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication
from .models import Plants


class PublicPlantView(APIView):
    authentication_classes = []

    def get(self, request, token):
        plant = get_object_or_404(Plants, public_share_token=token)
        return Response({
            'status': 'success',
            'data': {
                'product_name': plant.product_name,
                'scientific_name': plant.scientific_name,
                'product_image': plant.product_image,
                'category': plant.category,
                'light_requirement': plant.light_requirement,
                'watering_frequency': plant.watering_frequency,
                'description': plant.description,
                'identification_confidence': plant.identification_confidence,
            },
        })


class SharePlantView(APIView):
    authentication_classes = [SupabaseAuthentication]

    def post(self, request, id):
        if not getattr(request.user, 'can_manage', False):
            return Response({'status': 'error', 'data': 'Permission required.'}, status=403)
        plant = get_object_or_404(Plants, id=id)
        if not plant.public_share_token:
            plant.public_share_token = secrets.token_urlsafe(24)
            plant.save(update_fields=['public_share_token'])
        return Response({'status': 'success', 'data': {
            'token': plant.public_share_token,
        }})


class PlantIdentificationView(APIView):
    authentication_classes = [SupabaseAuthentication]
    parser_classes = [MultiPartParser]

    def post(self, request):
        import os

        if not getattr(request.user, 'can_manage', False):
            return Response({'status': 'error', 'data': 'Permission required.'}, status=403)

        image = request.FILES.get('image')
        api_key = os.environ.get('PLANTNET_API_KEY')
        if not image:
            return Response({'status': 'error', 'data': 'Image is required.'}, status=400)
        if not api_key:
            return Response({'status': 'error', 'data': 'PlantNet is not configured.'}, status=503)

        try:
            response = requests.post(
                f'https://my-api.plantnet.org/v2/identify/all?api-key={api_key}',
                files={'images': (image.name, image.read(), image.content_type)},
                data={'include-related-images': 'false'},
                timeout=20,
            )
        except requests.RequestException:
            return Response({'status': 'error', 'data': 'PlantNet is unavailable.'}, status=502)

        if response.status_code != 200:
            return Response({'status': 'error', 'data': 'PlantNet could not identify the image.'}, status=response.status_code)

        payload = response.json()
        suggestions = []
        for result in payload.get('results', [])[:5]:
            species = result.get('species', {}) or {}
            suggestions.append({
                'scientific_name': species.get('scientificNameWithoutAuthor') or species.get('scientificName'),
                'common_names': species.get('commonNames', [])[:5],
                'confidence': result.get('score'),
            })
        return Response({'status': 'success', 'data': suggestions})
