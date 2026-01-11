from rest_framework import serializers
from .models import BloodRequest
from blood.models import BloodGroup

class BloodRequestSerializer(serializers.ModelSerializer):
    requester = serializers.StringRelatedField(read_only=True)
    reviewed_by = serializers.StringRelatedField(read_only=True)

    blood_group_name = serializers.CharField(write_only=True)

    class Meta:
        model = BloodRequest
        fields = [
            'id',
            'requester',
            'blood_group',
            'blood_group_name',
            'units',
            'reason',
            'status',
            'doctor_comment',
            'reviewed_by',
            'created_at'
        ]
        read_only_fields = [
            'blood_group',
            'status',
            'doctor_comment',
            'reviewed_by',
            'created_at'
        ]

    def validate_blood_group_name(self, value):
        try:
            return BloodGroup.objects.get(name=value)
        except BloodGroup.DoesNotExist:
            raise serializers.ValidationError("Invalid blood group name")

    def create(self, validated_data):
        blood_group = validated_data.pop('blood_group_name')
        return BloodRequest.objects.create(
            blood_group=blood_group,
            **validated_data
        )
