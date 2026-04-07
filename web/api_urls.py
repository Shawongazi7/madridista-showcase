"""
API URL configuration for web app.
"""
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api import ContactMessageViewSet, UserViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'contact', ContactMessageViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls')),
]
