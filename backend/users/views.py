"""
Vues API : inscription, JWT, profil, mot de passe.
"""
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import get_user_model

from .models import UserProfile
from .serializers import (
    RegisterSerializer,
    UserSerializer,
    ProfileUpdateSerializer,
    ChangePasswordSerializer,
    PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer,
)
from .permissions import IsOwnerOrStaff

User = get_user_model()


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Ajoute user (id, email, role) dans la réponse JWT."""

    def validate(self, attrs):
        data = super().validate(attrs)
        data["user"] = UserSerializer(self.user).data
        return data


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class RegisterView(generics.CreateAPIView):
    """Inscription (client par défaut)."""
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {"message": "Inscription réussie.", "user": UserSerializer(user).data},
            status=status.HTTP_201_CREATED,
        )


class ProfileView(generics.RetrieveUpdateAPIView):
    """Profil de l'utilisateur connecté (lecture / mise à jour)."""
    permission_classes = [IsAuthenticated]

    def get_object(self):
        user = self.request.user
        profile, _ = UserProfile.objects.get_or_create(user=user)
        return profile

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return ProfileUpdateSerializer
        return UserSerializer

    def retrieve(self, request, *args, **kwargs):
        return Response(UserSerializer(request.user).data)


class ChangePasswordView(APIView):
    """Changement de mot de passe (utilisateur connecté)."""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        if not user.check_password(serializer.validated_data["old_password"]):
            return Response(
                {"old_password": "Mot de passe actuel incorrect."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user.set_password(serializer.validated_data["new_password"])
        user.save()
        return Response({"message": "Mot de passe modifié."})


class PasswordResetRequestView(APIView):
    """Demande de réinitialisation (envoi email avec token - bonus email)."""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]
        try:
            user = User.objects.get(email=email)
            # Génération token simple (en prod : utiliser PasswordResetTokenGenerator)
            from django.contrib.auth.tokens import default_token_generator
            from django.core.mail import send_mail
            token = default_token_generator.make_token(user)
            reset_link = f"{request.build_absolute_uri('/')[:-1]}/reset-password?token={token}&uid={user.pk}"
            send_mail(
                "Réinitialisation mot de passe",
                f"Lien : {reset_link}",
                None,
                [email],
                fail_silently=True,
            )
        except User.DoesNotExist:
            pass
        return Response({"message": "Si cet email existe, un lien a été envoyé."})


class PasswordResetConfirmView(APIView):
    """Confirmation réinitialisation (token + nouveau mot de passe)."""
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        from django.contrib.auth.tokens import default_token_generator
        try:
            user = User.objects.get(pk=serializer.validated_data["uid"])
            if default_token_generator.check_token(user, serializer.validated_data["token"]):
                user.set_password(serializer.validated_data["new_password"])
                user.save()
                return Response({"message": "Mot de passe réinitialisé."})
        except (User.DoesNotExist, TypeError):
            pass
        return Response(
            {"message": "Lien invalide ou expiré."},
            status=status.HTTP_400_BAD_REQUEST,
        )
