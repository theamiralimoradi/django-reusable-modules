from django.db import transaction
from django.utils import timezone

from .models import Permission, Role, RolePermission, UserRole


def get_active_roles(user):
    """Return roles currently assigned to an authenticated user."""
    if not getattr(user, "is_authenticated", False):
        return Role.objects.none()
    return Role.objects.filter(
        user_assignments__user=user
    ).filter(
        models_q_expiry()
    ).distinct()


def models_q_expiry():
    from django.db.models import Q

    return Q(user_assignments__expires_at__isnull=True) | Q(
        user_assignments__expires_at__gt=timezone.now()
    )


def has_role(user, role):
    """Check a role by Role instance, slug, or name."""
    if not getattr(user, "is_authenticated", False):
        return False
    if getattr(user, "is_superuser", False):
        return True
    lookup = {"pk": role.pk} if isinstance(role, Role) else {"slug": role}
    return UserRole.objects.filter(user=user, role__in=Role.objects.filter(**lookup)).filter(
        models_q_expiry()
    ).exists()


def has_permission(user, codename):
    """Check a permission codename inherited through any active role."""
    if not getattr(user, "is_authenticated", False):
        return False
    if getattr(user, "is_superuser", False):
        return True
    return RolePermission.objects.filter(
        role__user_assignments__user=user,
        permission__codename=codename,
    ).filter(models_q_expiry()).exists()


@transaction.atomic
def assign_role(user, role, *, assigned_by=None, expires_at=None):
    """Assign a role idempotently; pass a Role or its slug."""
    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    assignment, _ = UserRole.objects.get_or_create(
        user=user,
        role=role_obj,
        defaults={"assigned_by": assigned_by, "expires_at": expires_at},
    )
    return assignment


@transaction.atomic
def revoke_role(user, role):
    """Remove a role assignment. Returns the number of deleted assignments."""
    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    deleted, _ = UserRole.objects.filter(user=user, role=role_obj).delete()
    return deleted


@transaction.atomic
def grant_permission(role, permission):
    """Grant a permission to a role idempotently."""
    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    permission_obj = (
        permission
        if isinstance(permission, Permission)
        else Permission.objects.get(codename=permission)
    )
    relation, _ = RolePermission.objects.get_or_create(
        role=role_obj, permission=permission_obj
    )
    return relation


@transaction.atomic
def revoke_permission(role, permission):
    """Revoke a permission from a role."""
    role_obj = role if isinstance(role, Role) else Role.objects.get(slug=role)
    permission_obj = (
        permission
        if isinstance(permission, Permission)
        else Permission.objects.get(codename=permission)
    )
    deleted, _ = RolePermission.objects.filter(
        role=role_obj, permission=permission_obj
    ).delete()
    return deleted
