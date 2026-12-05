# Django Reusable Modules

Reusable Django starter modules for accounts, payments, audit logging, notifications, and common utilities.

> Initial starter-kit release. Payment integration currently includes a mock gateway only; configure and test a real provider before production use.

## Modules

- `toolkit.accounts`: custom user model, registration, login, logout, and profile pages.
- `toolkit.payments`: payment model, gateway interface, mock gateway, payment services and views.
- `toolkit.audit`: audit-event model and service helper.
- `toolkit.notifications`: notification model and service helper.
- `toolkit.core`: timestamp/UUID base models and health check.
- `toolkit.common`: pagination and permission helpers.

## Quick start

1. Install requirements: `pip install -r requirements.txt`.
2. Add the required toolkit apps to `INSTALLED_APPS`.
3. Configure `AUTH_USER_MODEL = "accounts.User"` according to the app labels in your project.
4. Include the relevant toolkit URL configurations.
5. Run migrations: `python manage.py migrate`.

See `config/settings_snippet.py`, `docs/ARCHITECTURE.md`, and `docs/SECURITY.md` before integrating.

## Status

This is a reusable starter kit, not a production-certified package. The payment gateway is a mock implementation. Add provider-specific callbacks, idempotency, signature verification, secrets management, and automated tests before production deployment.
