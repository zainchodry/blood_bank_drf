from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import BloodRequest
from .serializers import BloodRequestSerializer
from .permissions import IsRequester, IsDoctorAdmin

from blood.models import BloodStock

class BloodRequestViewSet(ModelViewSet):
    queryset = BloodRequest.objects.select_related('blood_group', 'requester')
    serializer_class = BloodRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'REQUESTER':
            return self.queryset.filter(requester=user)
        return self.queryset

    def perform_create(self, serializer):
        serializer.save(requester=self.request.user)

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsRequester()]
        if self.action in ['approve', 'reject']:
            return [IsAuthenticated(), IsDoctorAdmin()]
        return [IsAuthenticated()]

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        req = self.get_object()
        stock = BloodStock.objects.filter(
            blood_group=req.blood_group
        ).first()

        if not stock or stock.units < req.units:
            req.status = 'REJECTED'
            req.doctor_comment = 'Insufficient stock'
        else:
            stock.units -= req.units
            stock.save()
            req.status = 'APPROVED'
            req.doctor_comment = request.data.get('comment', '')

        req.reviewed_by = request.user
        req.save()
        return Response({'message': 'Request processed'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        req = self.get_object()
        req.status = 'REJECTED'
        req.doctor_comment = request.data.get('comment', '')
        req.reviewed_by = request.user
        req.save()
        return Response({'message': 'Request rejected'})
