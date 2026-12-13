class EasyShopError(Exception):
    """Kelas dasar untuk kesalahan pada aplikasi EasyShop."""


class InvalidDataError(EasyShopError):
    """Data masukan tidak valid."""


class InsufficientStockError(EasyShopError):
    """Jumlah barang yang diminta melebihi stok."""


class PaymentFailedError(EasyShopError):
    """Pembayaran tidak berhasil diproses."""
