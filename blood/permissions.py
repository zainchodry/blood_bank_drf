from rest_framework.permissions import BasePermission

class IsAdminDoctorStaff(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['ADMIN', 'DOCTOR', 'STAFF']
