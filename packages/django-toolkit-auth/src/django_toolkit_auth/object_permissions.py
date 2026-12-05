from django.contrib.contenttypes.models import ContentType
from django.db import transaction

from .models import (
    Permission,
    RoleObjectPermission,
    UserObjectPermission,
)
from .rbac import has_role


def _permission(permission):
    if isinstance(permission, Permission):
        return permission
    return Permission.objects.get(codename=permission)


def _target(obj):
    if obj.pk is None:
        raise ValueError("Object permissions require a saved model instance.")
    return ContentType.objects.get_for_model(obj, for_concrete_model=False), str(obj.pk)


@transaction.atomic
def grant_object_permission(user, permission, obj, *, tenant_id=""):
    """Grant a user permission on one object, optionally within a tenant."""
    content_type, object_id = _target(obj)
    grant, _ = UserObjectPermission.objects.get_or_create(
        user=user,
        permission=_permission(permission),
        content_type=content_type,
        object_id=object_id,
        tenant_id=str(tenant_id or ""),
    )
    return grant


@transaction.atomic
def revoke_object_permission(user, permission, obj, *, tenant_id=""):
    """Revoke a direct object permission; returns the deleted row count."""
    content_type, object_id = _target(obj)
    deleted, _ = UserObjectPermission.objects.filter(
        user=user,
        permission=_permission(permission),
        content_type=content_type,
        object_id=object_id,
        tenant_id=str(tenant_id or ""),
    ).delete()
    return deleted


@transaction.atomic
def grant_role_object_permission(role, permission, obj, *, tenant_id=""):
    """Grant a role permission on one object, optionally within a tenant."""
    from .models import Role

    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    content_type, object_id = _target(obj)
    grant, _ = RoleObjectPermission.objects.get_or_create(
        role=role_obj,
        permission=_permission(permission),
        content_type=content_type,
        object_id=object_id,
        tenant_id=str(tenant_id or ""),
    )
    return grant


@transaction.atomic
def revoke_role_object_permission(role, permission, obj, *, tenant_id=""):
    """Revoke a role's object permission; returns the deleted row count."""
    from .models import Role

    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    content_type, object_id = _target(obj)
    deleted, _ = RoleObjectPermission.objects.filter(
        role=role_obj,
        permission=_permission(permission),
        content_type=content_type,
        object_id=object_id,
        tenant_id=str(tenant_id or ""),
    ).delete()
    return deleted


def has_object_permission(user, permission, obj, *, tenant_id=""):
    """Check direct or active-role access to an object in the exact tenant scope."""
    if not getattr(user, "is_authenticated", False):
        return False
    if getattr(user, "is_superuser", False):
        return True

    content_type, object_id = _target(obj)
    permission_obj = _permission(permission)
    scope = str(tenant_id or "")
    direct = UserObjectPermission.objects.filter(
        user=user,
        permission=permission_obj,
        content_type=content_type,
        object_id=object_id,
        tenant_id=scope,
    ).exists()
    if direct:
        return True

    role_ids = [
        role.pk for role in user.toolkit_role_assignments.select_related("role").all()
        if role.is_active
    ]
    if not role_ids:
        return False
    return RoleObjectPermission.objects.filter(
        role_id__in=role_ids,
        permission=permission_obj,
        content_type=content_type,
        object_id=object_id,
        tenant_id=scope,
    ).exists()
