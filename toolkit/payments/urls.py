from django.urls import path
from . import views
app_name = 'payments'
urlpatterns = [path('start/', views.start_payment_view, name='start'), path('callback/', views.callback_view, name='callback')]
