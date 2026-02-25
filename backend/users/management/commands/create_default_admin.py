"""
Crée un utilisateur admin par défaut pour l'interface (email: admin@admin.com, mot de passe: admin).
Usage : python manage.py create_default_admin
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

DEFAULT_EMAIL = "admin@admin.com"
DEFAULT_PASSWORD = "admin"


class Command(BaseCommand):
    help = "Crée l'utilisateur admin par défaut (admin@admin.com / admin)"

    def handle(self, *args, **options):
        if User.objects.filter(email=DEFAULT_EMAIL).exists():
            self.stdout.write(self.style.WARNING("L'admin par défaut existe déjà."))
            return
        user = User(
            email=DEFAULT_EMAIL,
            first_name="Admin",
            last_name="",
            role=User.Role.ADMIN,
            is_staff=True,
            is_superuser=True,
            is_active=True,
        )
        user.set_password(DEFAULT_PASSWORD)
        user.save()
        self.stdout.write(self.style.SUCCESS("Admin par défaut créé : %s / %s" % (DEFAULT_EMAIL, DEFAULT_PASSWORD)))
