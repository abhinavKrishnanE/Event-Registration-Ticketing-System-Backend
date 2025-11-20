from django.db import models

from user.models import User


class Event(models.Model):
    title = models.CharField(max_length=30)
    description = models.TextField()
    category = models.ForeignKey("Category", on_delete=models.SET_NULL, null=True)
    venue = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    event_capacity = models.CharField(max_length=30)
    banner = models.ImageField(null=True, blank=True)
    organizer_name = models.CharField(max_length=30)
    organizer_contact = models.CharField(max_length=12)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True)


class Category(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()