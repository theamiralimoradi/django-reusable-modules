import uuid
from django.conf import settings
from django.db import models
from toolkit.core.models import TimeStampedModel

class Payment(TimeStampedModel):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        SUCCESS = 'success', 'Success'
        FAILED = 'failed', 'Failed'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='payments')
    amount = models.PositiveBigIntegerField(help_text='Amount in the smallest currency unit defined by your project')
    currency = models.CharField(max_length=8, default='IRR')
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    gateway = models.CharField(max_length=40, default='mock')
    authority = models.CharField(max_length=128, blank=True, db_index=True)
    reference_id = models.CharField(max_length=128, blank=True)
    description = models.CharField(max_length=255, blank=True)
    idempotency_key = models.CharField(max_length=80, unique=True)
