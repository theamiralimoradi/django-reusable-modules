from functools import wraps

from django.core.exceptions import PermissionDenied


def permission_required(codename, *, raise_exception=True):
    """Protect a view using a Django Toolkit permission codename."""

    def decorator(view_func):
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            from .rbac import has_permission

            if not has_permission(request.user, codename):
                if raise_exception:
                    raise PermissionDenied
                from django.contrib.auth.views import redirect_to_login

                return redirect_to_login(request.get_full_path())
            return view_func(request, *args, **kwargs)

        return wrapped

    return decorator


def role_required(role, *, raise_exception=True):
    """Protect a view using a Django Toolkit role slug."""

    def decorator(view_func):
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            from .rbac import has_role

            if not has_role(request.user, role):
                if raise_exception:
                    raise PermissionDenied
                from django.contrib.auth.views import redirect_to_login

                return redirect_to_login(request.get_full_path())
            return view_func(request, *args, **kwargs)

        return wrapped

    return decorator
