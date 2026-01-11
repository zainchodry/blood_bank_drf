from rest_framework import serializers
from .models import BloodDonation
from blood.models import BloodGroup

class BloodDonationSerializer(serializers.ModelSerializer):
    donor = serializers.StringRelatedField(read_only=True)

    blood_group_name = serializers.CharField(write_only=True)
    blood_group = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = BloodDonation
        fields = [
            'id',
            'donor',
            'blood_group',
            'blood_group_name',
            'units',
            'status',
            'staff_comment',
            'created_at'
        ]
        read_only_fields = ['blood_group', 'status', 'staff_comment', 'created_at']

    def validate_blood_group_name(self, value):
        try:
            return BloodGroup.objects.get(name=value)
        except BloodGroup.DoesNotExist:
            raise serializers.ValidationError("Invalid blood group name")

    def create(self, validated_data):
        blood_group = validated_data.pop('blood_group_name')
        return BloodDonation.objects.create(
            blood_group=blood_group,
            **validated_data
        )
