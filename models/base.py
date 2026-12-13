from abc import ABC, abstractmethod


class PaymentGateway(ABC):
    """Kontrak abstrak untuk metode pembayaran."""

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        """Memproses pembayaran dan mengembalikan status berhasil/gagal."""
        raise NotImplementedError
