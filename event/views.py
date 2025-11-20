from django.shortcuts import render
from rest_framework.generics import ListAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Event
from .serializers import EventSerializer

class CreateEvent(CreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]


class ListEventsView(ListAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer