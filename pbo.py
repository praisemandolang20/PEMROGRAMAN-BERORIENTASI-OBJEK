import json

from exceptions.custom_exceptions import EasyShopError
from models.domain import (
    CreditCardPayment,
    Customer,
    EWalletPayment,
    Product,
)
from models.services import ShopService
from storage.persistence import JsonStorage


def seed_data(service: ShopService) -> None:
    """Menambahkan data contoh hanya jika data belum tersedia."""
    if not service.products:
        service.add_product(Product("P001", "Mouse Wireless", 85000, 15))
        service.add_product(Product("P002", "Keyboard", 150000, 10))
        service.add_product(Product("P003", "Headset", 125000, 8))
    if not service.customers:
        service.register_customer(
            Customer("C001", "Pelanggan Demo", "demo@email.com")
        )


def main() -> None:
    service = ShopService()
    storage = JsonStorage()

    try:
        storage.load(service)
        seed_data(service)

        while True:
            print("\n========== EASYSHOP ==========")
            print("1. Lihat produk")
            print("2. Buat pesanan dan bayar")
            print("3. Lihat riwayat pesanan")
            print("4. Simpan data")
            print("0. Keluar")
            choice = input("Pilih menu: ").strip()

            if choice == "1":
                service.list_products()

            elif choice == "2":
                service.list_products()
                customer_id = input("ID pelanggan [C001]: ").strip() or "C001"
                product_id = input("ID produk: ").strip().upper()
                quantity = int(input("Jumlah: "))
                order_id = f"ORD{len(service.orders) + 1:03d}"

                order = service.create_order(
                    order_id, customer_id, {product_id: quantity}
                )
                print(f"Subtotal : Rp{order.subtotal:,.0f}")
                print(f"Pajak 11%: Rp{order.tax:,.0f}")
                print(f"Total    : Rp{order.total:,.0f}")
                print("Metode pembayaran: 1. Kartu Kredit | 2. E-Wallet")
                method = input("Pilih pembayaran: ").strip()

                if method == "1":
                    payment = CreditCardPayment("Pelanggan Demo")
                elif method == "2":
                    payment = EWalletPayment("E-Wallet Demo")
                else:
                    raise EasyShopError("Metode pembayaran tidak tersedia.")

                service.process_order(order, payment)
                print(f"Pesanan {order.order_id} berhasil. Status: {order.status}")
                storage.save(service)

            elif choice == "3":
                print("\n=== RIWAYAT PESANAN ===")
                if not service.orders:
                    print("Belum ada transaksi.")
                for order in service.orders:
                    print(
                        f"{order.order_id} | {order.customer.name} | "
                        f"Rp{order.total:,.0f} | {order.status}"
                    )

            elif choice == "4":
                storage.save(service)
                print("Data berhasil disimpan.")

            elif choice == "0":
                storage.save(service)
                print("Terima kasih telah menggunakan EasyShop.")
                break

            else:
                print("Pilihan menu tidak tersedia.")

    except ValueError:
        print("Input jumlah harus berupa angka bulat.")
    except EasyShopError as error:
        print(f"Transaksi tidak dapat diproses: {error}")
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as error:
        print(f"Masalah penyimpanan/data: {error}")
    else:
        print("Sesi aplikasi selesai tanpa kesalahan.")
    finally:
        print("Aplikasi EasyShop ditutup.")


if __name__ == "__main__":
    main()
