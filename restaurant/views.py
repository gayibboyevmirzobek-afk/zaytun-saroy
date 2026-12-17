from django.shortcuts import render
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Dish, Reservation, SiteConfig, SiteContent
from .serializers import DishSerializer, ReservationSerializer, SiteConfigSerializer, SiteContentSerializer


def index_view(request):
    return render(request, 'restaurant/index.html')


class DishViewSet(viewsets.ModelViewSet):
    serializer_class = DishSerializer

    def get_queryset(self):
        queryset = Dish.objects.all()
        category = self.request.query_params.get('category')
        if category and category != 'all':
            queryset = queryset.filter(category=category)
        return queryset


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


@api_view(['GET', 'POST'])
def site_contents_view(request):
    if request.method == 'GET':
        items = SiteContent.objects.all()
        data = {item.key: item.value for item in items}
        return Response(data)

    # POST: accept dict of {key: value} or list of {key, value}
    payload = request.data
    if isinstance(payload, dict):
        entries = payload.items()
    elif isinstance(payload, list):
        entries = [(item.get('key'), item.get('value')) for item in payload if item.get('key')]
    else:
        return Response({'detail': 'Noto‘g‘ri format'}, status=status.HTTP_400_BAD_REQUEST)

    for key, value in entries:
        SiteContent.objects.update_or_create(key=key, defaults={'value': value})

    items = SiteContent.objects.all()
    return Response({item.key: item.value for item in items}, status=status.HTTP_200_OK)


@api_view(['GET', 'PATCH', 'PUT'])
def site_config_view(request):
    config, _ = SiteConfig.objects.get_or_create(pk=1)
    if request.method == 'GET':
        return Response(SiteConfigSerializer(config).data)

    serializer = SiteConfigSerializer(config, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
