from typing import Dict, List

from exceptions.custom_exceptions import InvalidDataError
from models.domain import Customer, Order, Product
from models.base import PaymentGateway


class ShopService:
    """Service layer yang mengoordinasikan objek dan proses bisnis."""

    def __init__(self) -> None:
        self.products: Dict[str, Product] = {}
        self.customers: Dict[str, Customer] = {}
        self.orders: List[Order] = []

    def add_product(self, product: Product) -> None:
        if product.product_id in self.products:
            raise InvalidDataError("ID produk sudah digunakan.")
        self.products[product.product_id] = product

    def register_customer(self, customer: Customer) -> None:
        if customer.customer_id in self.customers:
            raise InvalidDataError("ID pelanggan sudah digunakan.")
        self.customers[customer.customer_id] = customer

    def create_order(
        self, order_id: str, customer_id: str, cart: dict[str, int]
    ) -> Order:
        if customer_id not in self.customers:
            raise InvalidDataError("Pelanggan tidak ditemukan.")
        if not cart:
            raise InvalidDataError("Keranjang belanja masih kosong.")

        order = Order(order_id, self.customers[customer_id])
        for product_id, quantity in cart.items():
            if product_id not in self.products:
                raise InvalidDataError(f"Produk {product_id} tidak ditemukan.")
            order.add_item(self.products[product_id], quantity)
        self.orders.append(order)
        return order

    def process_order(self, order: Order, payment: PaymentGateway) -> None:
        order.checkout(payment)

    def list_products(self) -> None:
        print("\n=== DAFTAR PRODUK ===")
        if not self.products:
            print("Belum ada produk.")
        for product in self.products.values():
            print(
                f"{product.product_id} | {product.name} | "
                f"Rp{product.price:,.0f} | Stok: {product.stock}"
            )
