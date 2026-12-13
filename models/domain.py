from typing import List

from exceptions.custom_exceptions import (
    InsufficientStockError,
    InvalidDataError,
    PaymentFailedError,
)
from models.base import PaymentGateway


class Product:
    def __init__(self, product_id: str, name: str, price: float, stock: int) -> None:
        self.product_id = product_id
        self.name = name
        self.__price = 0.0
        self.__stock = 0
        self.price = price
        self.stock = stock

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            raise InvalidDataError("Harga harus lebih dari nol.")
        self.__price = float(value)

    @property
    def stock(self) -> int:
        return self.__stock

    @stock.setter
    def stock(self, value: int) -> None:
        if not isinstance(value, int) or value < 0:
            raise InvalidDataError("Stok harus berupa integer dan tidak negatif.")
        self.__stock = value

    def reduce_stock(self, quantity: int) -> None:
        if not isinstance(quantity, int) or quantity <= 0:
            raise InvalidDataError("Jumlah pembelian harus berupa integer positif.")
        if quantity > self.__stock:
            raise InsufficientStockError(
                f"Stok {self.name} tidak cukup. Stok tersedia: {self.__stock}."
            )
        self.__stock -= quantity

    @classmethod
    def create_discounted_product(
        cls, product_id: str, name: str, price: float,
        stock: int, discount_percent: float
    ) -> "Product":
        if not 0 <= discount_percent <= 100:
            raise InvalidDataError("Diskon harus berada pada rentang 0–100 persen.")
        discounted_price = price * (1 - discount_percent / 100)
        if discounted_price <= 0:
            raise InvalidDataError("Harga setelah diskon harus lebih dari nol.")
        return cls(product_id, name, discounted_price, stock)

    @staticmethod
    def calculate_tax(amount: float, tax_percent: float = 11.0) -> float:
        if amount < 0 or not 0 <= tax_percent <= 100:
            raise InvalidDataError("Nilai pajak atau jumlah transaksi tidak valid.")
        return amount * tax_percent / 100

    def to_dict(self) -> dict:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "stock": self.stock,
        }


class Customer:
    def __init__(self, customer_id: str, name: str, email: str) -> None:
        if not customer_id.strip() or not name.strip() or "@" not in email:
            raise InvalidDataError("ID, nama pelanggan, atau email tidak valid.")
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def to_dict(self) -> dict:
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
        }


class CreditCardPayment(PaymentGateway):
    def __init__(self, card_holder: str) -> None:
        super().__init__()
        self.card_holder = card_holder

    def process_payment(self, amount: float) -> bool:
        print(f"Simulasi pembayaran kartu kredit atas nama {self.card_holder}.")
        return amount > 0


class EWalletPayment(PaymentGateway):
    def __init__(self, wallet_name: str) -> None:
        super().__init__()
        self.wallet_name = wallet_name

    def process_payment(self, amount: float) -> bool:
        print(f"Simulasi pembayaran melalui {self.wallet_name}.")
        return amount > 0


class OrderItem:
    """Komponen item pesanan yang dibuat dan dimiliki oleh Order."""

    def __init__(self, product: Product, quantity: int) -> None:
        if not isinstance(quantity, int) or quantity <= 0:
            raise InvalidDataError("Jumlah item harus berupa integer positif.")
        if quantity > product.stock:
            raise InsufficientStockError(f"Stok {product.name} tidak mencukupi.")
        self.product = product
        self.quantity = quantity
        self.unit_price = product.price

    @property
    def subtotal(self) -> float:
        return self.unit_price * self.quantity

    def to_dict(self) -> dict:
        return {
            "product_id": self.product.product_id,
            "product_name": self.product.name,
            "unit_price": self.unit_price,
            "quantity": self.quantity,
            "subtotal": self.subtotal,
        }


class Order:
    TAX_PERCENT = 11.0

    def __init__(self, order_id: str, customer: Customer) -> None:
        self.order_id = order_id
        self.customer = customer  # Aggregation: Customer dibuat di luar Order.
        self.items: List[OrderItem] = []  # Composition: Order membuat OrderItem.
        self.status = "MENUNGGU PEMBAYARAN"

    def add_item(self, product: Product, quantity: int) -> None:
        self.items.append(OrderItem(product, quantity))

    @property
    def subtotal(self) -> float:
        return sum(item.subtotal for item in self.items)

    @property
    def tax(self) -> float:
        return Product.calculate_tax(self.subtotal, self.TAX_PERCENT)

    @property
    def total(self) -> float:
        return self.subtotal + self.tax

    def checkout(self, payment: PaymentGateway) -> None:
        if not self.items:
            raise InvalidDataError("Pesanan belum memiliki produk.")
        for item in self.items:
            if item.quantity > item.product.stock:
                raise InsufficientStockError(
                    f"Stok {item.product.name} berubah dan tidak mencukupi."
                )
        if not payment.process_payment(self.total):
            raise PaymentFailedError("Pembayaran gagal.")
        for item in self.items:
            item.product.reduce_stock(item.quantity)
        self.status = "LUNAS"

    def to_dict(self) -> dict:
        return {
            "order_id": self.order_id,
            "customer": self.customer.to_dict(),
            "items": [item.to_dict() for item in self.items],
            "subtotal": round(self.subtotal, 2),
            "tax": round(self.tax, 2),
            "total": round(self.total, 2),
            "status": self.status,
        }
