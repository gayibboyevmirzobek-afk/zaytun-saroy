from django.db import models


class Dish(models.Model):
    CATEGORY_CHOICES = [
        ('Milliy Taomlar', 'Milliy Taomlar'),
        ('Yevropa Oshxonasi', 'Yevropa Oshxonasi'),
        ('Shirinliklar', 'Shirinliklar'),
        ('Ichimliklar', 'Ichimliklar'),
    ]

    name = models.CharField(max_length=200, verbose_name="Taom nomi")
    category = models.CharField(max_length=60, choices=CATEGORY_CHOICES, default='Milliy Taomlar', verbose_name="Kategoriya")
    price = models.CharField(max_length=80, verbose_name="Narxi")
    badge = models.CharField(max_length=80, blank=True, default="Yangi Taom", verbose_name="Yorliq")
    desc = models.TextField(verbose_name="Tavsif")
    image = models.URLField(
        max_length=500,
        blank=True,
        default="https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=800&q=80",
        verbose_name="Rasm URL"
    )
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-id']
        verbose_name = "Taom"
        verbose_name_plural = "Taomlar"

    def __str__(self):
        return f"{self.name} ({self.price})"


class SiteContent(models.Model):
    key = models.CharField(max_length=100, unique=True, verbose_name="Kalit")
    value = models.TextField(verbose_name="Qiymat")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sayt matni"
        verbose_name_plural = "Sayt matnlari"

    def __str__(self):
        return self.key


class SiteConfig(models.Model):
    video_url = models.URLField(
        max_length=600,
        default="https://assets.mixkit.co/videos/preview/mixkit-chef-preparing-a-dish-in-a-restaurant-kitchen-41761-large.mp4",
        verbose_name="Hero video URL"
    )
    accent = models.CharField(max_length=20, default="#d4af37", verbose_name="Asosiy rang")
    accent_light = models.CharField(max_length=20, default="#f3d266", verbose_name="Ochiq urg‘u rangi")
    accent_dark = models.CharField(max_length=20, default="#aa8820", verbose_name="To‘q urg‘u rangi")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sayt sozlamasi"
        verbose_name_plural = "Sayt sozlamalari"

    def __str__(self):
        return f"Sozlamalar #{self.pk}"


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('confirmed', 'Tasdiqlangan'),
        ('cancelled', 'Bekor qilingan'),
    ]

    name = models.CharField(max_length=150, verbose_name="Mehmon ismi")
    phone = models.CharField(max_length=50, verbose_name="Telefon")
    guests = models.CharField(max_length=50, default="4 kishi", verbose_name="Mehmonlar soni")
    date = models.DateField(verbose_name="Sana")
    time = models.TimeField(verbose_name="Vaqt")
    note = models.CharField(max_length=300, blank=True, verbose_name="Qo‘shimcha istak")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holati")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Stol band qilish"
        verbose_name_plural = "Stol band qilishlar"

    def __str__(self):
        return f"{self.name} - {self.date} {self.time} ({self.guests})"
