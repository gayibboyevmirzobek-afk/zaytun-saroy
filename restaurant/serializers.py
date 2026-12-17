from rest_framework import serializers
from .models import Dish, Reservation, SiteConfig, SiteContent


class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = ['id', 'name', 'category', 'price', 'badge', 'desc', 'image', 'is_available', 'created_at']


class SiteContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteContent
        fields = ['id', 'key', 'value', 'updated_at']


class SiteConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteConfig
        fields = ['id', 'video_url', 'accent', 'accent_light', 'accent_dark', 'updated_at']


class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ['id', 'name', 'phone', 'guests', 'date', 'time', 'note', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']
