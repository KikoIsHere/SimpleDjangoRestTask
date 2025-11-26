from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'teams', views.TeamViewSet)
router.register(r'people', views.PersonViewSet)
router.register(r'praises', views.PraiseViewSet)

urlpatterns = [
    path('', include(router.urls)),
]