from django.conf import settings
from django.db import models
from toolkit.core.models import TimeStampedModel

class Notification(TimeStampedModel):
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=180)
    message = models.TextField()
    read_at = models.DateTimeField(null=True, blank=True)
    target_url = models.URLField(blank=True)
    class Meta:
        ordering = ('-created_at',)
