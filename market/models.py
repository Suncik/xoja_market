from django.db import models

class Category(models.Model):
    """
    Do'kon bo'limlari (kategoriyalar) jadvali
    Masalan: Sabzavot & mevalar, Sut mahsulotlari va h.k.
    """
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    slug = models.SlugField(unique=True, help_text="URL va JavaScript filtrlash uchun qisqa nom (masalan: meva, sut)")
    icon_class = models.CharField(max_length=50, help_text="FontAwesome ikonkasi klassi (masalan: fa-leaf)")
    bg_color = models.CharField(max_length=20, help_text="Karta foni uchun hex-kod (masalan: #E8F5E9)")

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name


class Product(models.Model):
    """
    Do'kondagi mahsulotlar jadvali
    """
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Bo'limi")
    name = models.CharField(max_length=200, verbose_name="Mahsulot nomi")
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Narxi (so'mda)")
    unit = models.CharField(max_length=50, default="1 kg", help_text="Masalan: 1 kg, 1 dona, 1.5 L", verbose_name="O'lchov birligi")
    icon = models.CharField(max_length=10, help_text="Mahsulot emojisi (masalan: 🍅, 🥛, 🥩)", verbose_name="Ikonka / Emoji")
    is_available = models.BooleanField(default=True, verbose_name="Sotuvda bormi?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Order(models.Model):
    """
    Savatchadan tushadigan buyurtmalar jadvali
    """
    DELIVERY_CHOICES = [
        ('delivery', 'Yetkazib berish'),
        ('pickup', 'Olib ketish'),
    ]

    customer_name = models.CharField(max_length=100, verbose_name="Mijoz ismi")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    address = models.CharField(max_length=255, blank=True, null=True, verbose_name="Manzili")
    delivery_type = models.CharField(max_length=20, choices=DELIVERY_CHOICES, default='delivery', verbose_name="Etkazib berish turi")
    comment = models.TextField(blank=True, null=True, verbose_name="Mijoz izohi")
    total_amount = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="Umumiy summa (so'm)")
    is_processed = models.BooleanField(default=False, verbose_name="Ko'rib chiqildimi?")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Buyurtma vaqti")

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.customer_name}"
    


class OrderItem(models.Model):
    """
    Buyurtma ichidagi mahsulotlar (Savat tarkibi)
    """
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name="Buyurtma")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, verbose_name="Mahsulot")
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name="Sotilgan narxi")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Soni")

    class Meta:
        verbose_name = "Buyurtma mahsuloti"
        verbose_name_plural = "Buyurtma mahsulotlari"

    def __str__(self):
        return f"{self.product.name if self.product else 'O\'chirilgan mahsulot'} x {self.quantity}"