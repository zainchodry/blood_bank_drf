from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('DOCTOR', 'Doctor'),
        ('STAFF', 'Staff'),
        ('DONOR', 'Donor'),
        ('REQUESTER', 'Requester'),
    )

    phone = serializers.CharField(required=True)
    address = serializers.CharField(required=True)
    role = serializers.ChoiceField(choices=ROLE_CHOICES)
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'address', 'role', 'password', 'confirm_password']

    def validate(self, attrs):
        email = attrs.get('email')
        phone = attrs.get('phone')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError("Email already exists")

        if len(phone) != 11 or not phone.isdigit():
            raise serializers.ValidationError("Phone number must be exactly 11 digits")

        if password != confirm_password:
            raise serializers.ValidationError("Passwords do not match")

        password_validation.validate_password(password)

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user
    

class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, attrs):
        user = self.context['request'].user

        if attrs['new_password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Passwords do not match")

        if not user.check_password(attrs['old_password']):
            raise serializers.ValidationError("Old password is incorrect")

        password_validation.validate_password(attrs['new_password'], user)

        return attrs

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user
    
    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user
    
class Profile(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'address', 'is_active']

