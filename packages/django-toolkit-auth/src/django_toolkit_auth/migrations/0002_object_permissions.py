import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("contenttypes", "0002_remove_content_type_name"),
        ("django_toolkit_auth", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="UserObjectPermission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("object_id", models.CharField(max_length=64)),
                ("tenant_id", models.CharField(blank=True, help_text="Tenant identifier. Empty means this grant is not tenant-scoped.", max_length=128)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("content_type", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="contenttypes.contenttype")),
                ("permission", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="django_toolkit_auth.permission")),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="toolkit_object_permissions", to=settings.AUTH_USER_MODEL)),
            ],
            options={
                "indexes": [models.Index(fields=["content_type", "object_id", "tenant_id"], name="djt_uobj_target_idx")],
                "constraints": [models.UniqueConstraint(fields=("user", "permission", "content_type", "object_id", "tenant_id"), name="djt_unique_user_obj_perm")],
            },
        ),
        migrations.CreateModel(
            name="RoleObjectPermission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("object_id", models.CharField(max_length=64)),
                ("tenant_id", models.CharField(blank=True, help_text="Tenant identifier. Empty means this grant is not tenant-scoped.", max_length=128)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("content_type", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="contenttypes.contenttype")),
                ("permission", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="django_toolkit_auth.permission")),
                ("role", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="object_permissions", to="django_toolkit_auth.role")),
            ],
            options={
                "indexes": [models.Index(fields=["content_type", "object_id", "tenant_id"], name="djt_robj_target_idx")],
                "constraints": [models.UniqueConstraint(fields=("role", "permission", "content_type", "object_id", "tenant_id"), name="djt_unique_role_obj_perm")],
            },
        ),
    ]
