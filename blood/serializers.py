from rest_framework import serializers
from .models import BloodGroup, BloodStock

class BloodGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodGroup
        fields = '__all__'


class BloodStockSerializer(serializers.ModelSerializer):
    blood_group = BloodGroupSerializer(read_only=True)
    blood_group_id = serializers.PrimaryKeyRelatedField(
        queryset=BloodGroup.objects.all(),
        source='blood_group',
        write_only=True
    )

    class Meta:
        model = BloodStock
        fields = ['id', 'blood_group', 'blood_group_id', 'units', 'last_updated']
    