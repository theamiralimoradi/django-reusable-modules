import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

from django_toolkit_auth.models import Permission, Role, UserRole
from django_toolkit_auth.rbac import (
    assign_role, grant_permission, has_permission, has_role, revoke_role,
)


@pytest.mark.django_db
def test_role_assignment_and_permission_grant():
    user = get_user_model().objects.create_user(username="alice", password="secret")
    role = Role.objects.create(name="Content Editor")
    permission = Permission.objects.create(
        name="Publish articles", codename="articles.publish"
    )

    assignment = assign_role(user, role)
    assert isinstance(assignment, UserRole)
    assert has_role(user, role.slug) is True
    assert has_permission(user, "articles.publish") is False

    grant_permission(role, permission)
    assert has_permission(user, "articles.publish") is True


@pytest.mark.django_db
def test_expired_role_does_not_grant_access():
    user = get_user_model().objects.create_user(username="bob", password="secret")
    role = Role.objects.create(name="Expired role")
    assign_role(user, role, expires_at=timezone.now() - timedelta(seconds=1))
    assert has_role(user, role.slug) is False


@pytest.mark.django_db
def test_anonymous_user_has_no_access():
    class Anonymous:
        is_authenticated = False

    assert has_role(Anonymous(), "admin") is False
    assert has_permission(Anonymous(), "system.manage") is False


@pytest.mark.django_db
def test_revoke_role_removes_assignment():
    user = get_user_model().objects.create_user(username="carol", password="secret")
    role = Role.objects.create(name="Reviewer")
    assign_role(user, role)
    assert revoke_role(user, role) == 1
    assert has_role(user, role.slug) is False
