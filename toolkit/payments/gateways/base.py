from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass
class PaymentStartResult:
    authority: str
    redirect_url: str

@dataclass
class PaymentVerifyResult:
    success: bool
    reference_id: str = ''
    message: str = ''

class PaymentGateway(ABC):
    @abstractmethod
    def start(self, *, payment, callback_url: str) -> PaymentStartResult:
        raise NotImplementedError

    @abstractmethod
    def verify(self, *, payment, callback_data: dict) -> PaymentVerifyResult:
        raise NotImplementedError
