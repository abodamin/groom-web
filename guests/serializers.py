from rest_framework import serializers
from .models import Guest


class GuestSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()

    class Meta:
        model = Guest
        fields = '__all__'
        read_only_fields = ['couple']


class GuestBulkCreateSerializer(serializers.Serializer):
    guests = GuestSerializer(many=True)

    def create(self, validated_data):
        guests_data = validated_data['guests']
        couple = self.context['request'].user
        guests = [Guest(couple=couple, **guest_data) for guest_data in guests_data]
        return Guest.objects.bulk_create(guests)
