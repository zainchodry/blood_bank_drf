from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import BloodDonation
from .serializers import BloodDonationSerializer
from .permissions import IsDonor, IsStaffAdminDoctor

from blood.models import BloodStock

class BloodDonationViewSet(ModelViewSet):
    queryset = BloodDonation.objects.select_related('blood_group', 'donor')
    serializer_class = BloodDonationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'DONOR':
            return self.queryset.filter(donor=user)
        return self.queryset

    def perform_create(self, serializer):
        serializer.save(donor=self.request.user)

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsDonor()]
        return [IsAuthenticated(), IsStaffAdminDoctor()]

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        donation = self.get_object()
        donation.status = 'APPROVED'

        stock, _ = BloodStock.objects.get_or_create(
            blood_group=donation.blood_group
        )
        stock.units += donation.units
        stock.save()

        donation.save()
        return Response({'message': 'Donation approved'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        donation = self.get_object()
        donation.status = 'REJECTED'
        donation.staff_comment = request.data.get('comment', '')
        donation.save()
        return Response({'message': 'Donation rejected'})
