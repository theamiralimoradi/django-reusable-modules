from django.contrib import admin

from .models import (
    Permission,
    Role,
    RoleObjectPermission,
    RolePermission,
    UserObjectPermission,
    UserRole,
)


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_system", "created_at")
    search_fields = ("name", "slug")
    list_filter = ("is_system",)


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ("codename", "name")
    search_fields = ("codename", "name")


admin.site.register((RolePermission, UserRole, UserObjectPermission, RoleObjectPermission))
