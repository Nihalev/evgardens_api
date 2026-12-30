from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .authentication import SupabaseAuthentication
from .serializers import PlatsSerializer
from .models import Plants
from .audit import record_admin_action
from .throttling import IpRateThrottle


class PlantView(APIView):
    authentication_classes = [SupabaseAuthentication]
    throttle_classes = [IpRateThrottle]

    def _require_authentication(self, request):
        if not request.user.is_authenticated:
            return Response(
                {'status': 'error', 'data': 'Authentication required.'},
                status=status.HTTP_401_UNAUTHORIZED,
            )
        return None

    def _require_admin(self, request):
        unauthorized = self._require_authentication(request)
        if unauthorized:
            return unauthorized
        if not getattr(request.user, 'can_manage', False):
            return Response(
                {'status': 'error', 'data': 'Administrator access required.'},
                status=status.HTTP_403_FORBIDDEN,
            )
        return None

    def post(self, request):
        unauthorized = self._require_admin(request)
        if unauthorized:
            return unauthorized
        serializer = PlatsSerializer(data=request.data)
        if serializer.is_valid():
            plant = serializer.save()
            record_admin_action(request.user, 'create', plant, {'product_name': plant.product_name})
            return Response({"status": "success", "data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({"status": "error", "data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    def get(self,reqest,id=None):
        if id:
            item = Plants.objects.get(id=id)
            serializer = PlatsSerializer(item)
            return Response({"status":"success","data":serializer.data},status=status.HTTP_200_OK)
        items = Plants.objects.all()
        serializer = PlatsSerializer(items, many=True)
        # return Response({"status": "success", "data": serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.data)
    
    def patch(self,reqest,id=None):
        unauthorized = self._require_admin(reqest)
        if unauthorized:
            return unauthorized
        item = Plants.objects.get(id=id)
        serializer = PlatsSerializer(item,data=reqest.data,partial=True)
        if serializer.is_valid():
            before_name = item.product_name
            plant = serializer.save()
            record_admin_action(
                reqest.user,
                'update',
                plant,
                {'product_name_before': before_name, 'product_name_after': plant.product_name},
            )
            return Response({"status": "success", "data": serializer.data},status=status.HTTP_200_OK)
        else:
            return Response({"status": "error", "data": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        
    def delete(self,request,id=None):
        unauthorized = self._require_admin(request)
        if unauthorized:
            return unauthorized
        item =  get_object_or_404(Plants,id=id)
        deleted_name = item.product_name
        item.delete()
        record_admin_action(request.user, 'delete', item, {'product_name': deleted_name})
        return Response({"status":"success","data":"item_deleted"})
