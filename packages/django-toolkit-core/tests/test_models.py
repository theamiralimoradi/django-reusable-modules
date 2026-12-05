from django.db import models
from django_toolkit_core.models import TimeStampedModel, UUIDModel

def test_base_models_are_abstract():
    assert TimeStampedModel._meta.abstract
    assert UUIDModel._meta.abstract

def test_timestamp_fields_exist():
    assert isinstance(TimeStampedModel._meta.get_field("created_at"),models.DateTimeField)
    assert isinstance(TimeStampedModel._meta.get_field("updated_at"),models.DateTimeField)
