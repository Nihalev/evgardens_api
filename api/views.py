from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Plants
from .serializers import PlantsSerializer


class PlantView(APIView):
    def post(self, request):
        serializer = PlantsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'status': 'success', 'data': serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {'status': 'error', 'data': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def get(self, request, id=None):
        if id is not None:
            item = get_object_or_404(Plants, id=id)
            serializer = PlantsSerializer(item)
            return Response(
                {'status': 'success', 'data': serializer.data},
                status=status.HTTP_200_OK,
            )
        items = Plants.objects.all()
        serializer = PlantsSerializer(items, many=True)
        return Response(serializer.data)

    def patch(self, request, id=None):
        if id is None:
            return Response(
                {'status': 'error', 'data': 'Plant id is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        item = get_object_or_404(Plants, id=id)
        serializer = PlantsSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'status': 'success', 'data': serializer.data},
                status=status.HTTP_200_OK,
            )
        return Response(
            {'status': 'error', 'data': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, id=None):
        if id is None:
            return Response(
                {'status': 'error', 'data': 'Plant id is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        item = get_object_or_404(Plants, id=id)
        item.delete()
        return Response({'status': 'success', 'data': 'item_deleted'})