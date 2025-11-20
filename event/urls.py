from django.urls import path

from .views import CreateEvent

urlpatterns = [
    path('createevent/', CreateEvent.as_view()),
]