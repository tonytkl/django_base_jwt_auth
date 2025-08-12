from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import BasePermission


class AllowPostOnly(BasePermission):
    """
    Custom permission to only allow POST requests.
    """

    def has_permission(self, request, view):
        if request.method != "POST":
            raise MethodNotAllowed(request.method)
        return True
