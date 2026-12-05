from django.conf import settings
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Role(models.Model):
    """A named collection of permissions assignable to users."""

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    is_system = models.BooleanField(default=False)
    permissions = models.ManyToManyField(
        "Permission", through="RolePermission", related_name="roles", blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("name",)
        indexes = [models.Index(fields=("name",))]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Permission(models.Model):
    """Application-level permission identified by a stable codename."""

    name = models.CharField(max_length=120)
    codename = models.SlugField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("codename",)

    def __str__(self):
        return self.codename


class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey(
        Permission, on_delete=models.CASCADE, related_name="permission_roles"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("role", "permission"), name="djt_unique_role_perm")
        ]

    def __str__(self):
        return f"{self.role.slug}:{self.permission.codename}"


class UserRole(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="toolkit_role_assignments"
    )
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="user_assignments")
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="toolkit_role_grants",
    )
    assigned_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "role"), name="djt_unique_user_role")
        ]
        indexes = [models.Index(fields=("user", "expires_at"))]

    @property
    def is_active(self):
        return self.expires_at is None or self.expires_at > timezone.now()

    def __str__(self):
        return f"{self.user_id}:{self.role.slug}"


class ObjectPermissionBase(models.Model):
    """Permission attached to one Django model instance, optionally in a tenant."""

    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.CharField(max_length=64)
    content_object = GenericForeignKey("content_type", "object_id")
    tenant_id = models.CharField(
        max_length=128,
        blank=True,
        help_text="Tenant identifier. Empty means this grant is not tenant-scoped.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True
        indexes = [
            models.Index(fields=("content_type", "object_id", "tenant_id")),
        ]


class UserObjectPermission(ObjectPermissionBase):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="toolkit_object_permissions"
    )

    class Meta(ObjectPermissionBase.Meta):
        constraints = [
            models.UniqueConstraint(
                fields=("user", "permission", "content_type", "object_id", "tenant_id"),
                name="djt_unique_user_obj_perm",
            )
        ]


class RoleObjectPermission(ObjectPermissionBase):
    role = models.ForeignKey(
        Role, on_delete=models.CASCADE, related_name="object_permissions"
    )

    class Meta(ObjectPermissionBase.Meta):
        constraints = [
            models.UniqueConstraint(
                fields=("role", "permission", "content_type", "object_id", "tenant_id"),
                name="djt_unique_role_obj_perm",
            )
        ]
