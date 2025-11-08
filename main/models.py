from django.db import models

class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, verbose_name="Назва товару")
    short_description = models.CharField(max_length=200, verbose_name="Короткий опис")
    description = models.TextField(verbose_name="Повний опис")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна (грн)")
    image = models.ImageField(upload_to="products/", verbose_name="Зображення товару")

    def __str__(self):
        return f"{self.name} — {self.price} грн"

# Функції для відображення
def getShop():
    return reversed(list(Product.objects.all()))

def getShopById(id):
    return Product.objects.all().filter(id=id)
