# Authorization examples

These snippets assume `django-toolkit-auth` is installed, its migrations have been applied, and the relevant role/permission records exist. They are integration examples, not a complete project configuration.

## 1. Create a role and grant a permission

```python
from django_toolkit_auth.models import Permission, Role
from django_toolkit_auth.rbac import assign_role, grant_permission

editor, _ = Role.objects.get_or_create(name="Content Editor")
publish, _ = Permission.objects.get_or_create(
    codename="articles.publish",
    defaults={"name": "Publish articles"},
)

grant_permission(editor, publish)
assign_role(user, editor)
```

## 2. Protect a function-based view

```python
from django_toolkit_auth.decorators import permission_required

@permission_required("articles.publish")
def publish_article(request):
    # Validate the article and perform the application-specific operation.
    ...
```

## 3. Check an object-level permission

```python
from django_toolkit_auth.models import Permission
from django_toolkit_auth.object_permissions import (
    grant_object_permission,
    has_object_permission,
)

view_invoice = Permission.objects.get(codename="billing.invoice.read")
grant_object_permission(
    user,
    view_invoice,
    invoice,
    tenant_id=str(request.tenant.pk),
)

allowed = has_object_permission(
    request.user,
    view_invoice,
    invoice,
    tenant_id=str(request.tenant.pk),
)
```

## Security reminders

- Derive tenant identity from trusted, authenticated request context.
- Filter tenant-owned querysets before retrieving objects.
- Do not expose unrestricted role or permission assignment to end users.
- Add application-specific ownership checks and tests.
- Read [the security guide](../docs/SECURITY.md) before production use.
