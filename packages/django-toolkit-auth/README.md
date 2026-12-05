# django-toolkit-auth

Optional email authentication backend. It does not define or replace your User model.

Add `django_toolkit_auth.backends.EmailBackend` to AUTHENTICATION_BACKENDS. Use a unique email field; duplicate emails are rejected safely.
