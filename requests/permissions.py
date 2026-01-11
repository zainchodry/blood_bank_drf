from rest_framework.permissions import BasePermission

class IsRequester(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'REQUESTER'


class IsDoctorAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['DOCTOR', 'ADMIN']
