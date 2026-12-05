import uuid
from .base import PaymentGateway, PaymentStartResult, PaymentVerifyResult

class MockGateway(PaymentGateway):
    """Local development gateway. Never use for real transactions."""
    def start(self, *, payment, callback_url: str) -> PaymentStartResult:
        authority = str(uuid.uuid4())
        return PaymentStartResult(authority, f'{callback_url}?payment_id={payment.pk}&mock_authority={authority}')

    def verify(self, *, payment, callback_data: dict) -> PaymentVerifyResult:
        ok = callback_data.get('status') == 'success'
        return PaymentVerifyResult(ok, f'MOCK-{payment.pk}' if ok else '', 'Mock result')
