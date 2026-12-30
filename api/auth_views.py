from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication


class AuthStatusView(APIView):
    authentication_classes = [SupabaseAuthentication]

    def get(self, request):
        if not request.user.is_authenticated:
            return Response({'authenticated': False, 'role': None})
        return Response({
            'authenticated': True,
            'email': request.user.email,
            'role': request.user.role,
        })
