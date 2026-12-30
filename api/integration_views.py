import hashlib
import hmac
import json
import secrets
import uuid

import requests
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication
from .integration_models import DiseasePestEntry, Webhook
from .models import Plants


class WebhookView(APIView):
    authentication_classes = [SupabaseAuthentication]

    def post(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        name = (request.data.get('name') or 'EV Gardens webhook').strip()
        url = request.data.get('url', '').strip()
        events = request.data.get('events', [])
        if not url:
            return Response({'status': 'error', 'data': 'Webhook URL is required.'}, status=400)
        secret = secrets.token_urlsafe(32)
        webhook = Webhook.objects.create(name=name, url=url, secret=secret, events=events)
        return Response({'status': 'success', 'data': {
            'id': webhook.id,
            'name': webhook.name,
            'url': webhook.url,
            'events': webhook.events,
            'secret': secret,
        }}, status=201)

    def get(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        return Response({'status': 'success', 'data': list(Webhook.objects.values('id', 'name', 'url', 'events', 'active', 'created_at'))})


def deliver_webhook(webhook, event, payload):
    event_id = str(uuid.uuid4())
    body = json.dumps({'id': event_id, 'event': event, 'data': payload}).encode('utf-8')
    signature = hmac.new(webhook.secret.encode('utf-8'), body, hashlib.sha256).hexdigest()
    try:
        response = requests.post(webhook.url, data=body, headers={
            'Content-Type': 'application/json',
            'X-EVGarden-Signature': f'sha256={signature}',
            'X-EVGarden-Event': event,
            'X-EVGarden-Delivery': event_id,
        }, timeout=10)
        return response.status_code
    except requests.RequestException:
        return None


class DiseasePestView(APIView):
    authentication_classes = [SupabaseAuthentication]

    def get(self, request, plant_id):
        if not getattr(request.user, 'can_manage', False):
            return Response({'status': 'error', 'data': 'Permission required.'}, status=403)
        entries = DiseasePestEntry.objects.filter(plant_id=plant_id)
        return Response({'status': 'success', 'data': list(entries.values(
            'id', 'kind', 'name', 'severity', 'treatment', 'resolved', 'observed_at'
        ))})

    def post(self, request, plant_id):
        if not getattr(request.user, 'can_manage', False):
            return Response({'status': 'error', 'data': 'Permission required.'}, status=403)
        plant = get_object_or_404(Plants, id=plant_id)
        kind = request.data.get('kind')
        severity = request.data.get('severity')
        name = (request.data.get('name') or '').strip()
        if kind not in ('disease', 'pest') or severity not in ('low', 'medium', 'high') or not name:
            return Response({'status': 'error', 'data': 'Valid kind, severity, and name are required.'}, status=400)
        entry = DiseasePestEntry.objects.create(
            plant=plant,
            kind=kind,
            name=name,
            severity=severity,
            treatment=request.data.get('treatment', '').strip(),
            resolved=bool(request.data.get('resolved', False)),
        )
        for webhook in Webhook.objects.filter(active=True):
            if 'health.issue' in webhook.events:
                deliver_webhook(webhook, 'health.issue', {'plant_id': plant.id, 'issue_id': entry.id, 'kind': kind, 'name': name})
        return Response({'status': 'success', 'data': {
            'id': entry.id, 'kind': entry.kind, 'name': entry.name,
            'severity': entry.severity, 'treatment': entry.treatment,
            'resolved': entry.resolved, 'observed_at': entry.observed_at,
        }}, status=201)


class ClimateView(APIView):
    authentication_classes = []

    def get(self, request):
        latitude = request.query_params.get('latitude')
        longitude = request.query_params.get('longitude')
        try:
            latitude_value = float(latitude)
            longitude_value = float(longitude)
        except (TypeError, ValueError):
            return Response({'status': 'error', 'data': 'Latitude and longitude are required.'}, status=400)

        try:
            response = requests.get('https://api.open-meteo.com/v1/forecast', params={
                'latitude': latitude_value,
                'longitude': longitude_value,
                'current': 'temperature_2m,relative_humidity_2m,precipitation,weather_code',
                'daily': 'temperature_2m_max,temperature_2m_min,precipitation_probability_max',
                'timezone': 'auto',
                'forecast_days': 3,
            }, timeout=15)
            response.raise_for_status()
            weather = response.json()
        except requests.RequestException:
            return Response({'status': 'error', 'data': 'Climate data is unavailable.'}, status=502)

        current = weather.get('current', {})
        temperature = current.get('temperature_2m')
        humidity = current.get('relative_humidity_2m')
        precipitation = current.get('precipitation')
        recommendations = []
        if temperature is not None and temperature < 5:
            recommendations.append('Frost risk: protect sensitive plants and reduce watering.')
        elif temperature is not None and temperature > 32:
            recommendations.append('Heat stress risk: provide shade and check soil moisture.')
        if humidity is not None and humidity > 80:
            recommendations.append('High humidity: improve airflow and watch for fungal disease.')
        if precipitation is not None and precipitation > 1:
            recommendations.append('Rain detected: delay watering outdoor plants.')
        if not recommendations:
            recommendations.append('Conditions look moderate; follow each plant care schedule.')

        return Response({'status': 'success', 'data': {
            'location': {'latitude': latitude_value, 'longitude': longitude_value},
            'current': current,
            'daily': weather.get('daily', {}),
            'recommendations': recommendations,
        }})
