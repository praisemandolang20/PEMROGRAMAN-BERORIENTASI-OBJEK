# EasyShop – E-Commerce Inventory & Order Processing System

Capstone Project Pemrograman Berorientasi Objek (CSP2171), Python 3.12.

## Menjalankan aplikasi
1. Pastikan Python 3.12 terpasang.
2. Ekstrak ZIP source code.
3. Buka terminal pada folder `EasyShop_Capstone_PBO`.
4. Jalankan `python main.py`.

Tidak memerlukan library eksternal.

## Struktur
- `models/base.py`: kelas abstrak PaymentGateway.
- `models/domain.py`: Product, Customer, metode pembayaran, OrderItem, Order.
- `models/services.py`: service layer.
- `exceptions/custom_exceptions.py`: custom exception.
- `storage/persistence.py`: persistensi JSON menggunakan pathlib.
- `data/app_data.json`: data awal.
- `main.py`: program utama.

Pembayaran kartu kredit dan e-wallet pada aplikasi ini hanya simulasi pembelajaran.
