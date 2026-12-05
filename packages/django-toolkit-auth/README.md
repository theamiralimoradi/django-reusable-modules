# django-toolkit-auth

Reusable authentication, role-based access control (RBAC), and object-level authorization primitives for Django.

## Install

```bash
pip install django-toolkit-auth
```

Add the app to `INSTALLED_APPS` and run migrations:

```python
INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django_toolkit_auth",
]
```

```bash
python manage.py migrate
```

## Roles and permissions

```python
from django_toolkit_auth.models import Permission, Role
from django_toolkit_auth.rbac import assign_role, grant_permission, has_permission

editor = Role.objects.create(name="Content Editor")
publish = Permission.objects.create(name="Publish articles", codename="articles.publish")
grant_permission(editor, publish)
assign_role(request.user, editor)

if has_permission(request.user, "articles.publish"):
    ...
```

Use stable permission codenames such as `billing.invoice.read` or `users.invite`.
Role assignments and permission grants are idempotent. Assignments may have an optional
`expires_at`.

## Object-level permissions

A user or role can receive permission for one saved model instance:

```python
from django_toolkit_auth.models import Permission, Role
from django_toolkit_auth.object_permissions import (
    grant_object_permission,
    grant_role_object_permission,
    has_object_permission,
)

view_invoice = Permission.objects.get(codename="billing.invoice.read")
grant_object_permission(user, view_invoice, invoice, tenant_id="tenant-42")
grant_role_object_permission(Role.objects.get(slug="accountant"), view_invoice, invoice,
                             tenant_id="tenant-42")

if has_object_permission(request.user, view_invoice, invoice, tenant_id="tenant-42"):
    ...
```

The target must be saved. Object targets use Django ContentTypes, so the package can work with
different Django models without requiring a permission field on each model. Role-based object
grants respect role-assignment expiry.

## Tenant scope

Pass the tenant identifier on both grant and check operations. The check matches the exact
tenant identifier; a grant for one tenant does not authorize access in another. An empty
`tenant_id` is an unscoped grant and is checked only when the caller also uses the empty scope.
The package does not determine the current tenant for you: derive it from trusted, authenticated
request context and enforce tenant filtering in the queryset as well.

## Protect views

```python
from django_toolkit_auth.decorators import permission_required, role_required

@permission_required("articles.publish")
def publish_article(request):
    ...

@role_required("content-editor")
def editor_dashboard(request):
    ...
```

For class-based views, use `PermissionRequiredMixin` or `RoleRequiredMixin`.
Superusers bypass toolkit checks. Anonymous users are denied.

## Security boundary

This package provides application-level authorization primitives. It does not replace Django
authentication, model permissions, queryset tenant isolation, or object ownership checks. Always
filter querysets by the authenticated tenant before retrieving objects; do not rely on UI hiding.
Do not expose unrestricted role or permission assignment to end users.
