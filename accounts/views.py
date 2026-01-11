from django.shortcuts import render
from rest_framework import permissions, status, generics
from . models import *
from . serializers import *
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.views import APIView

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({"detail":"Refresh-Token is Required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            token.blacklist()
        except TokenError:
            return Response({"detail":"Invalid or Expired Token"}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"detail":"Logout Successfully"}, status=status.HTTP_205_RESET_CONTENT)
    
class PasswordChangeView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        serializers = PasswordChangeSerializer(data=request.data, context={'request':request})
        serializers.is_valid(raise_exception=True)
        return Response({"detail":"Password Change Successfully"}, status=status.HTTP_200_OK)
    
class ProfileView(APIView):
    def get(self, request):
        serializer = ProfileSerializer(request.user)
        return Response(serializer.data)
