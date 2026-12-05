# django-toolkit-auth

Reusable authentication and role-based access control (RBAC) primitives for Django.

## Install

```bash
pip install django-toolkit-auth
```

Add the app to `INSTALLED_APPS` and run migrations:

```python
INSTALLED_APPS = [
    # ...
    "django_toolkit_auth",
]
```

```bash
python manage.py migrate
```

## Create roles and permissions

```python
from django_toolkit_auth.models import Permission, Role
from django_toolkit_auth.rbac import assign_role, grant_permission, has_permission

editor = Role.objects.create(name="Content Editor")
publish = Permission.objects.create(
    name="Publish articles",
    codename="articles.publish",
)
grant_permission(editor, publish)
assign_role(request.user, editor)

if has_permission(request.user, "articles.publish"):
    ...
```

Role slugs are generated from names when omitted. Use stable permission codenames such as
`billing.invoice.read` or `users.invite`. Role assignment and permission grants are idempotent.
Assignments can have an optional `expires_at`.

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

For class-based views, use `PermissionRequiredMixin` or `RoleRequiredMixin` and set
`permission_required` or `role_required`.

Superusers bypass toolkit role and permission checks. Anonymous users are denied. Failed checks
raise Django's `PermissionDenied` by default.

## Scope and security

This package provides application-level RBAC. It does not replace Django's built-in model
permissions, authentication system, or object-level authorization. Enforce object ownership and
tenant boundaries separately, and never rely on hiding UI controls as an authorization boundary.
Create roles and permissions through trusted administrative code; do not expose unrestricted
role/permission assignment to end users.
