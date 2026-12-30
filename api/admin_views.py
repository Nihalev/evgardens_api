from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import SupabaseAuthentication
from .models import AuditLog
from .serializers import AuditLogSerializer
from .throttling import IpRateThrottle


class AuditLogView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]

    def get(self, request):
        if not getattr(request.user, 'is_admin', False):
            return Response({'status': 'error', 'data': 'Administrator access required.'}, status=403)
        limit = min(max(int(request.query_params.get('limit', 50)), 1), 200)
        logs = AuditLog.objects.all()[:limit]
        return Response({'status': 'success', 'data': AuditLogSerializer(logs, many=True).data})
