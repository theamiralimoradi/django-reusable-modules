from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'amount', 'currency', 'status', 'gateway', 'created_at')
    list_filter = ('status', 'gateway', 'currency')
    search_fields = ('authority', 'reference_id', 'user__email')
