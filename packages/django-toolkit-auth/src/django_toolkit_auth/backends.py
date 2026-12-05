from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend

class EmailBackend(ModelBackend):
    """Authenticate active users by their unique email address."""
    def authenticate(self,request,username=None,password=None,**kwargs):
        email=kwargs.get("email",username)
        if not email or not password:
            return None
        user_model=get_user_model()
        try:
            user=user_model._default_manager.get(email__iexact=email)
        except user_model.DoesNotExist:
            user_model().set_password(password)
            return None
        except user_model.MultipleObjectsReturned:
            return None
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
