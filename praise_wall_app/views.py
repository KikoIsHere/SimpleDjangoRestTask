from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .models import Team, Person, Praise
from .serializers import TeamSerializer, PraiseSerializer, PersonSerializer

# Create a custom class that disables delete method
class CustomModelViewSet(viewsets.ModelViewSet):
    
    def destroy(self, request, *args, **kwargs) -> Response:
        return Response(
            {"detail": "Delete operation is not allowed."},
            status=status.HTTP_405_METHOD_NOT_ALLOWED
        )        


class TeamViewSet(CustomModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    filter_backends = [DjangoFilterBackend]


class PersonViewSet(CustomModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['team']


class PraiseViewSet(CustomModelViewSet):
    queryset = Praise.objects.all()
    serializer_class = PraiseSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['person']
    ordering_fields = ['created_at']
    ordering = ['-created_at']  