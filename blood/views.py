from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import BloodGroup, BloodStock
from .serializers import BloodGroupSerializer, BloodStockSerializer
from .permissions import IsAdminDoctorStaff

class BloodGroupViewSet(ModelViewSet):
    queryset = BloodGroup.objects.all()
    serializer_class = BloodGroupSerializer
    permission_classes = [IsAuthenticated, IsAdminDoctorStaff]


class BloodStockViewSet(ModelViewSet):
    queryset = BloodStock.objects.select_related('blood_group')
    serializer_class = BloodStockSerializer
    permission_classes = [IsAuthenticated, IsAdminDoctorStaff]
