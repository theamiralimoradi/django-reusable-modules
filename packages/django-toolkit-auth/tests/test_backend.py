from django.contrib.auth.backends import ModelBackend
from django_toolkit_auth.backends import EmailBackend

def test_backend_extends_model_backend():
    assert issubclass(EmailBackend,ModelBackend)
