import secrets
from django.conf import settings
from django.core.signing import TimestampSigner, BadSignature
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication


class TeamInviteView(APIView):
    authentication_classes = [SupabaseAuthentication]

    def post(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        email = (request.data.get('email') or '').strip().lower()
        role = request.data.get('role', 'viewer')
        if role not in ('viewer', 'editor'):
            role = 'viewer'
        if not email or '@' not in email:
            return Response({'status': 'error', 'data': 'A valid email is required.'}, status=400)
        token = TimestampSigner(salt='evgardens-team').sign_object({'email': email, 'role': role, 'nonce': secrets.token_urlsafe(12)})
        invite_url = f"{request.data.get('base_url', 'https://ev-gardens.vercel.app')}/?invite={token}"
        return Response({'status': 'success', 'data': {'email': email, 'role': role, 'invite_url': invite_url}})


class TeamInviteVerifyView(APIView):
    authentication_classes = []

    def post(self, request):
        token = request.data.get('token', '')
        try:
            payload = TimestampSigner(salt='evgardens-team').unsign_object(token, max_age=7 * 24 * 60 * 60)
        except BadSignature:
            return Response({'status': 'error', 'data': 'Invite is invalid or expired.'}, status=400)
        return Response({'status': 'success', 'data': payload})
