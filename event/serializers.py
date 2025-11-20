from rest_framework.serializers import ModelSerializer

from .models import Event


class EventSerializer(ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'

    def create(self, validated_data):
        request = self.context.get('request')
        validated_data["created_by"] = request.user
        event = Event.objects.create(**validated_data)
        return event