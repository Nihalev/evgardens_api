import hashlib
import hmac
import json
import os
import uuid
from decimal import Decimal

import requests
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication
from .models import ContactInquiry, Plants, StoreOrder
from .throttling import IpRateThrottle


class ContactView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]
    parser_classes = [JSONParser]

    def post(self, request):
        data = request.data
        name = str(data.get('name', '')).strip()
        email = str(data.get('email', '')).strip().lower()
        subject = str(data.get('subject', '')).strip()
        message = str(data.get('message', '')).strip()
        if not name or '@' not in email or not subject or not message:
            return Response({'status': 'error', 'data': 'Name, valid email, subject and message are required.'}, status=400)
        inquiry = ContactInquiry.objects.create(name=name[:120], email=email[:254], subject=subject[:160], message=message[:5000])
        return Response({'status': 'success', 'data': {'id': inquiry.id, 'message': 'Your message was received.'}}, status=201)

    def get(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        messages = ContactInquiry.objects.all()[:100]
        return Response({'status': 'success', 'data': list(messages.values('id', 'name', 'email', 'subject', 'message', 'status', 'created_at'))})


class CheckoutView(APIView):
    authentication_classes = []
    throttle_classes = [IpRateThrottle]

    def post(self, request):
        key_id = os.environ.get('RAZORPAY_KEY_ID')
        key_secret = os.environ.get('RAZORPAY_KEY_SECRET')
        if not key_id or not key_secret:
            return Response({'status': 'error', 'data': 'Online checkout is not configured yet.'}, status=503)

        data = request.data
        name = str(data.get('customer_name', '')).strip()
        email = str(data.get('customer_email', '')).strip().lower()
        phone = str(data.get('customer_phone', '')).strip()
        address = data.get('address') or {}
        requested = data.get('items') or []
        if not name or '@' not in email or not phone or not isinstance(address, dict) or not requested:
            return Response({'status': 'error', 'data': 'Contact, address, and cart details are required.'}, status=400)

        item_ids = [line.get('plant_id') for line in requested if isinstance(line, dict)]
        if len(item_ids) != len(requested) or not item_ids:
            return Response({'status': 'error', 'data': 'Invalid cart items.'}, status=400)
        plants = {plant.id: plant for plant in Plants.objects.filter(id__in=item_ids)}
        lines = []
        total = Decimal('0.00')
        for line in requested:
            plant_id = line.get('plant_id')
            try:
                quantity = int(line.get('quantity', 0))
            except (TypeError, ValueError):
                quantity = 0
            plant = plants.get(plant_id)
            if not plant or quantity < 1 or quantity > 20:
                return Response({'status': 'error', 'data': 'Cart contains an invalid item or quantity.'}, status=400)
            if not plant.retail_price or plant.stock_quantity < quantity:
                return Response({'status': 'error', 'data': f'{plant.product_name} is unavailable in the requested quantity.'}, status=409)
            line_total = plant.retail_price * quantity
            total += line_total
            lines.append({
                'plant_id': plant.id,
                'name': plant.product_name,
                'quantity': quantity,
                'unit_price': str(plant.retail_price),
                'line_total': str(line_total),
            })

        receipt = f'vm-{uuid.uuid4().hex[:20]}'
        try:
            gateway_response = requests.post(
                'https://api.razorpay.com/v1/orders',
                auth=(key_id, key_secret),
                json={'amount': int(total * 100), 'currency': 'INR', 'receipt': receipt},
                timeout=15,
            )
        except requests.RequestException:
            return Response({'status': 'error', 'data': 'Payment service is temporarily unavailable.'}, status=502)
        if gateway_response.status_code not in (200, 201):
            return Response({'status': 'error', 'data': 'Could not initialize payment.'}, status=502)

        gateway = gateway_response.json()
        order = StoreOrder.objects.create(
            customer_name=name,
            customer_email=email,
            customer_phone=phone,
            address=address,
            items=lines,
            total_amount=total,
            status='payment_pending',
            gateway_order_id=gateway.get('id', ''),
        )
        return Response({'status': 'success', 'data': {
            'order_id': order.id,
            'gateway_order_id': gateway.get('id'),
            'amount': int(total * 100),
            'currency': 'INR',
            'key_id': key_id,
            'customer': {'name': name, 'email': email, 'phone': phone},
        }}, status=201)


class CheckoutVerifyView(APIView):
    authentication_classes = []
    throttle_classes = [IpRateThrottle]

    def post(self, request):
        key_secret = os.environ.get('RAZORPAY_KEY_SECRET', '')
        gateway_order_id = str(request.data.get('razorpay_order_id', ''))
        payment_id = str(request.data.get('razorpay_payment_id', ''))
        signature = str(request.data.get('razorpay_signature', ''))
        if not key_secret or not gateway_order_id or not payment_id or not signature:
            return Response({'status': 'error', 'data': 'Payment verification is not configured.'}, status=400)
        expected = hmac.new(key_secret.encode(), f'{gateway_order_id}|{payment_id}'.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, signature):
            return Response({'status': 'error', 'data': 'Payment signature is invalid.'}, status=400)

        with transaction.atomic():
            order = StoreOrder.objects.select_for_update().filter(gateway_order_id=gateway_order_id).first()
            if not order:
                return Response({'status': 'error', 'data': 'Order not found.'}, status=404)
            if order.status == 'paid':
                return Response({'status': 'success', 'data': {'order_id': order.id, 'status': order.status}})
            plants = []
            for line in order.items:
                plant = Plants.objects.select_for_update().filter(id=line['plant_id']).first()
                if not plant or plant.stock_quantity < line['quantity']:
                    order.status = 'paid_stock_review'
                    order.gateway_payment_id = payment_id
                    order.save(update_fields=['status', 'gateway_payment_id'])
                    return Response({'status': 'error', 'data': 'Payment received; stock needs manual review.'}, status=409)
                plants.append((plant, line['quantity']))
            for plant, quantity in plants:
                plant.stock_quantity -= quantity
                plant.save(update_fields=['stock_quantity', 'updated_at'])
            order.status = 'paid'
            order.gateway_payment_id = payment_id
            order.save(update_fields=['status', 'gateway_payment_id'])
        return Response({'status': 'success', 'data': {'order_id': order.id, 'status': order.status}})


class CheckoutWebhookView(APIView):
    authentication_classes = []
    throttle_classes = []

    def post(self, request):
        secret = os.environ.get('RAZORPAY_WEBHOOK_SECRET', '')
        signature = request.headers.get('X-Razorpay-Signature', '')
        if not secret or not signature:
            return Response({'status': 'error', 'data': 'Webhook verification is not configured.'}, status=503)
        expected = hmac.new(secret.encode(), request.body, hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, signature):
            return Response({'status': 'error', 'data': 'Invalid signature.'}, status=400)
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return Response({'status': 'error', 'data': 'Invalid payload.'}, status=400)
        if payload.get('event') == 'order.paid':
            entity = payload.get('payload', {}).get('order', {}).get('entity', {})
            gateway_id = entity.get('id')
            order = StoreOrder.objects.filter(gateway_order_id=gateway_id).first()
            if order and order.status not in ('paid', 'paid_stock_review'):
                with transaction.atomic():
                    order = StoreOrder.objects.select_for_update().get(id=order.id)
                    locked_plants = []
                    all_stock_available = True
                    for line in order.items:
                        plant = Plants.objects.select_for_update().filter(id=line['plant_id']).first()
                        if not plant or plant.stock_quantity < line['quantity']:
                            all_stock_available = False
                        else:
                            locked_plants.append((plant, line['quantity']))
                    if all_stock_available:
                        for plant, quantity in locked_plants:
                            plant.stock_quantity -= quantity
                            plant.save(update_fields=['stock_quantity', 'updated_at'])
                        order.status = 'paid'
                    else:
                        order.status = 'paid_stock_review'
                    order.gateway_payment_id = payload.get('payload', {}).get('payment', {}).get('entity', {}).get('id', '')
                    order.save(update_fields=['status', 'gateway_payment_id'])
        return Response({'status': 'success'})


class OrderAdminView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]

    def get(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        orders = StoreOrder.objects.all()[:200]
        return Response({'status': 'success', 'data': list(orders.values(
            'id', 'customer_name', 'customer_email', 'customer_phone', 'address', 'items',
            'total_amount', 'currency', 'status', 'created_at'
        ))})
