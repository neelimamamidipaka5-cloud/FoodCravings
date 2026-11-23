from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


class UserManager(BaseUserManager):
    """Create users with normalized email addresses and Django password hashes."""

    use_in_migrations = True

    @staticmethod
    def normalize_email_address(email):
        """Trim whitespace and use a consistent case for email identity."""
        if not email:
            return ""
        return BaseUserManager.normalize_email(email.strip()).casefold()

    def get_by_natural_key(self, username):
        """Make email-based authentication use the same normalization as creation."""
        return self.get(**{self.model.USERNAME_FIELD: self.normalize_email_address(username)})

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("An email address is required.")
        email = self.normalize_email_address(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        # Django superuser flags are explicit here; they are not derived from role.
        extra_fields.setdefault("role", User.Role.ADMIN)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("role") != User.Role.ADMIN:
            raise ValueError("A superuser must have the admin role.")
        if extra_fields.get("is_staff") is not True:
            raise ValueError("A superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("A superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = "customer", "Customer"
        OWNER = "owner", "Owner"
        ADMIN = "admin", "Admin"

    username = None
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def clean(self):
        super().clean()
        if self.email:
            self.email = UserManager.normalize_email_address(self.email)

    def save(self, *args, **kwargs):
        if self.email:
            self.email = UserManager.normalize_email_address(self.email)
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.email
