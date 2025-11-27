from rest_framework import permissions


class IsEmployer(permissions.BasePermission):
    """Only employers can create jobs"""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.role == "employer"


class IsFreelancer(permissions.BasePermission):
    """Only freelancers can apply to jobs"""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.role == "freelancer"
