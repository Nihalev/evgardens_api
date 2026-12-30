import os

import requests
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed


class SupabaseUser:
    is_authenticated = True

    def __init__(self, payload):
        self.id = payload.get('id')
        self.email = payload.get('email', '')
        self.username = self.email

    def __str__(self):
        return self.email


class SupabaseAuthentication(BaseAuthentication):
    def authenticate(self, request):
        authorization = request.headers.get('Authorization', '')
        if not authorization.startswith('Bearer '):
            return None

        token = authorization.removeprefix('Bearer ').strip()
        supabase_url = os.environ.get('SUPABASE_URL')
        publishable_key = os.environ.get('SUPABASE_PUBLISHABLE_KEY')
        if not supabase_url or not publishable_key:
            raise AuthenticationFailed('Authentication is not configured.')

        try:
            response = requests.get(
                f'{supabase_url.rstrip("/")}/auth/v1/user',
                headers={
                    'apikey': publishable_key,
                    'Authorization': f'Bearer {token}',
                },
                timeout=5,
            )
        except requests.RequestException as error:
            raise AuthenticationFailed('Authentication service unavailable.') from error

        if response.status_code != 200:
            raise AuthenticationFailed('Invalid or expired access token.')

        return SupabaseUser(response.json()), token
