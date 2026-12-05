import uuid
from django.conf import settings
from django.db import transaction
from .models import Payment
from .gateways.mock import MockGateway

def get_gateway():
    return MockGateway()

@transaction.atomic
def create_payment(*, user, amount: int, currency='IRR', description=''):
    payment = Payment.objects.create(user=user, amount=amount, currency=currency, description=description, idempotency_key=str(uuid.uuid4()), gateway=getattr(settings, 'PAYMENT_GATEWAY', 'mock'))
    result = get_gateway().start(payment=payment, callback_url=getattr(settings, 'PAYMENT_CALLBACK_URL', 'http://localhost:8000/payments/callback/'))
    payment.authority = result.authority
    payment.save(update_fields=['authority', 'updated_at'])
    return payment, result.redirect_url

@transaction.atomic
def verify_payment(*, payment, callback_data: dict):
    payment = Payment.objects.select_for_update().get(pk=payment.pk)
    if payment.status == Payment.Status.SUCCESS:
        return payment
    result = get_gateway().verify(payment=payment, callback_data=callback_data)
    payment.status = Payment.Status.SUCCESS if result.success else Payment.Status.FAILED
    payment.reference_id = result.reference_id
    payment.save(update_fields=['status', 'reference_id', 'updated_at'])
    return payment
