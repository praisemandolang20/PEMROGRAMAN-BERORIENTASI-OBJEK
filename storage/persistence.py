import json
from pathlib import Path

from models.domain import Customer, Order, OrderItem, Product
from models.services import ShopService


class JsonStorage:
    """Menyimpan dan memuat data aplikasi menggunakan JSON."""

    def __init__(self, file_path: str = "data/app_data.json") -> None:
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def save(self, service: ShopService) -> None:
        data = {
            "products": [p.to_dict() for p in service.products.values()],
            "customers": [c.to_dict() for c in service.customers.values()],
            "orders": [o.to_dict() for o in service.orders],
        }
        self.file_path.write_text(
            json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8"
        )

    def load(self, service: ShopService) -> None:
        if not self.file_path.exists():
            return
        data = json.loads(self.file_path.read_text(encoding="utf-8"))

        for row in data.get("products", []):
            service.products[row["product_id"]] = Product(
                row["product_id"], row["name"], row["price"], row["stock"]
            )
        for row in data.get("customers", []):
            service.customers[row["customer_id"]] = Customer(
                row["customer_id"], row["name"], row["email"]
            )
        for saved in data.get("orders", []):
            customer_data = saved["customer"]
            customer_id = customer_data["customer_id"]
            customer = service.customers.get(customer_id)
            if customer is None:
                customer = Customer(**customer_data)
                service.customers[customer_id] = customer

            order = Order(saved["order_id"], customer)
            for row in saved.get("items", []):
                product = service.products.get(row["product_id"])
                if product is not None:
                    item = OrderItem.__new__(OrderItem)
                    item.product = product
                    item.quantity = row["quantity"]
                    item.unit_price = row["unit_price"]
                    order.items.append(item)
            order.status = saved["status"]
            service.orders.append(order)
