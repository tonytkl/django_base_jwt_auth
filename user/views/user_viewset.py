from rest_framework import status, viewsets
from rest_framework.response import Response

from user.permissions import AllowPostOnly
from user.serializers.user_serializer import UserSerializer


class UserRegistrationViewset(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    permission_classes = [AllowPostOnly]

    def get_queryset(self):
        pass

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {"detail": "User created successfully"}, status=status.HTTP_201_CREATED
        )
