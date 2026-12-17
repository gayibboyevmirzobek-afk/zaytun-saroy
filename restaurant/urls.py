from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import DishViewSet, ReservationViewSet, site_config_view, site_contents_view

router = DefaultRouter()
router.register(r'dishes', DishViewSet, basename='dish')
router.register(r'reservations', ReservationViewSet, basename='reservation')

urlpatterns = [
    path('', include(router.urls)),
    path('contents/', site_contents_view, name='site-contents'),
    path('config/', site_config_view, name='site-config'),
]
