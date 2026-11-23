from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase


User = get_user_model()


class UserModelTests(TestCase):
    def test_email_is_unique_case_insensitively(self):
        User.objects.create_user("Person@Example.com", "First-password-123")
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(" person@example.COM ", "Second-password-123")

    def test_role_defaults_to_customer(self):
        user = User.objects.create_user("customer@example.com", "Strong-password-123")
        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_password_is_hashed(self):
        raw_password = "Strong-password-123"
        user = User.objects.create_user("hash@example.com", raw_password)
        self.assertNotEqual(user.password, raw_password)
        self.assertTrue(user.check_password(raw_password))

    def test_superuser_has_explicit_django_flags_and_admin_role(self):
        user = User.objects.create_superuser("admin@example.com", "Strong-password-123")
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertEqual(user.role, User.Role.ADMIN)

    def test_superuser_creation_rejects_non_admin_role(self):
        with self.assertRaisesMessage(ValueError, "A superuser must have the admin role."):
            User.objects.create_superuser(
                "customer-role@example.com",
                "Strong-password-123",
                role=User.Role.CUSTOMER,
            )

    def test_superuser_creation_rejects_is_staff_false(self):
        with self.assertRaisesMessage(ValueError, "A superuser must have is_staff=True."):
            User.objects.create_superuser(
                "no-staff@example.com",
                "Strong-password-123",
                is_staff=False,
            )

    def test_superuser_creation_rejects_is_superuser_false(self):
        with self.assertRaisesMessage(ValueError, "A superuser must have is_superuser=True."):
            User.objects.create_superuser(
                "not-superuser@example.com",
                "Strong-password-123",
                is_superuser=False,
            )

    def test_email_lookup_normalizes_case_and_surrounding_whitespace(self):
        created_user = User.objects.create_user("lookup@example.com", "Strong-password-123")
        found_user = User.objects.get_by_natural_key("  LOOKUP@EXAMPLE.COM  ")
        self.assertEqual(found_user.pk, created_user.pk)

    def test_admin_role_does_not_grant_django_staff_flags(self):
        user = User.objects.create_user(
            "role-admin@example.com",
            "Strong-password-123",
            role=User.Role.ADMIN,
        )
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
