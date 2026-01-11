from rest_framework.permissions import BasePermission

class IsDonor(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'DONOR'


class IsStaffAdminDoctor(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['STAFF', 'ADMIN', 'DOCTOR']
