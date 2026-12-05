from django.core.exceptions import PermissionDenied


class PermissionRequiredMixin:
    """Class-based-view mixin for a Django Toolkit permission codename."""

    permission_required = None

    def dispatch(self, request, *args, **kwargs):
        from .rbac import has_permission

        if not self.permission_required:
            raise ImproperlyConfigured(
                "Set permission_required on the view."
            )
        if not has_permission(request.user, self.permission_required):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)


class RoleRequiredMixin:
    """Class-based-view mixin for a Django Toolkit role slug."""

    role_required = None

    def dispatch(self, request, *args, **kwargs):
        from django.core.exceptions import ImproperlyConfigured
        from .rbac import has_role

        if not self.role_required:
            raise ImproperlyConfigured("Set role_required on the view.")
        if not has_role(request.user, self.role_required):
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)
