from .models import Notification

def notify(*, recipient, title, message, target_url=''):
    return Notification.objects.create(recipient=recipient, title=title, message=message, target_url=target_url)
