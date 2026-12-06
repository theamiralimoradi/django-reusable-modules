# Django Reusable Modules

![Project overview](docs/PROJECT_VISUAL.svg)

[![CI](https://github.com/theamiralimoradi/django-reusable-modules/actions/workflows/quality.yml/badge.svg)](https://github.com/theamiralimoradi/django-reusable-modules/actions/workflows/quality.yml)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A collection of reusable Django modules and separately packaged utilities for common backend concerns: authentication and authorization, account workflows, payments, audit events, notifications, and shared primitives.

The repository currently contains two layers:

- **Starter application modules** under `toolkit/`, intended to be integrated into a Django project and adapted to its settings.
- **Installable packages** under `packages/`, currently including `django-toolkit-auth`, `django-toolkit-common`, and `django-toolkit-core`.

## Repository map

| Path | Responsibility |
| --- | --- |
| `toolkit/accounts/` | User model, registration/login views, profile templates |
| `toolkit/payments/` | Payment model, gateway interface, mock gateway and service/view layer |
| `toolkit/audit/` | Audit event model and service helper |
| `toolkit/notifications/` | Notification model and service helper |
| `toolkit/core/` | Base model utilities and health-check endpoint |
| `toolkit/common/` | Pagination and permission helpers |
| `packages/django-toolkit-auth/` | Reusable authentication, RBAC and object-level authorization primitives |
| `packages/django-toolkit-common/` | Common pagination helpers |
| `packages/django-toolkit-core/` | Shared model primitives |

## Quick start: install the repository dependencies

Use Python 3.11 or newer and create a virtual environment:

```bash
git clone https://github.com/theamiralimoradi/django-reusable-modules.git
cd django-reusable-modules
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

Review these files before integrating modules:

- [Settings snippet](config/settings_snippet.py)
- [Architecture notes](docs/ARCHITECTURE.md)
- [Security notes](docs/SECURITY.md)
- [Roadmap](docs/ROADMAP.md)
- [Contributing guide](docs/CONTRIBUTING.md)

The starter modules are not a drop-in Django app for every project. Add only the required apps, verify app labels and settings against your project, include the relevant URL patterns, and generate/apply migrations in your own environment.

## Installable authentication package

The repository includes a separately packaged authorization library in `packages/django-toolkit-auth`. For local development, install it from the repository:

```bash
python -m pip install -e ./packages/django-toolkit-auth
```

Then follow the package-specific [installation and API guide](packages/django-toolkit-auth/README.md). The package provides role-based and object-level permission primitives; it does not replace Django's authentication system or tenant-scoped queryset filtering.

## Example: permission check

After configuring the package and creating the relevant role and permission records, an application can check a permission in a view:

```python
from django_toolkit_auth.decorators import permission_required

@permission_required("articles.publish")
def publish_article(request):
    # Perform the application-specific publish operation.
    ...
```

See the complete [RBAC and object-permission examples](examples/authorization.md).

## Payments: important limitation

The payment module currently includes a **mock gateway** to demonstrate the gateway interface. It is not connected to a real payment provider and must not be used to collect real payments.

Before production integration, implement and test provider-specific callbacks, signature verification, idempotency, secure secret handling, replay protection, and failure/reconciliation flows.

## Quality checks

Install development requirements and run:

```bash
python -m pip install -r requirements-dev.txt
ruff check .
pytest
```

A GitHub Actions workflow runs the configured quality checks. Check the Actions tab for the current result. The presence of a workflow file is not evidence that a particular run passed.

## Project status

This is an actively evolving starter repository, not a production-certified framework. Review the security notes and test each module in your own configuration before deployment. APIs and package boundaries may change while the project is in its early development stage.

Issues, focused bug reports, and pull requests are welcome. Read [CONTRIBUTING.md](docs/CONTRIBUTING.md) first.

## License

MIT. See [LICENSE](LICENSE).
