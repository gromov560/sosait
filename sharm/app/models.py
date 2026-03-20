from django.db import models
from datetime import datetime
from django.contrib import admin
from django.urls import reverse

# ==========================================
# МОДЕЛИ БЛОГА И КОММЕНТАРИЕВ (Из ЛР)
# ==========================================

class Blog(models.Model):
    title = models.CharField(max_length=100, unique_for_date="posted", verbose_name="Заголовок")
    description = models.TextField(verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Опубликована")
    image = models.FileField(default='temp.jpg', verbose_name="Путь к картинке")

    class Meta:
        db_table = "Posts"
        ordering = ["-posted"]
        verbose_name = "статья блога"
        verbose_name_plural = "статьи блога"

    def __str__(self):
        return self.title


class Comment(models.Model):
    text = models.TextField(verbose_name="Comment text")
    date = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Date")
    
    # Используем строковые ссылки вместо прямых импортов
    author = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name="Author")
    post = models.ForeignKey('Blog', on_delete=models.CASCADE, verbose_name="Post")
    
    def __str__(self):
        return f'Comment by {self.author} to {self.post}'
    
    class Meta:
        db_table = "Comments"
        verbose_name = "Comment"
        verbose_name_plural = "Comments to posts"
        ordering = ["-date"]

# ==========================================
# НОВЫЕ МОДЕЛИ ДЛЯ КУРСОВОГО ПРОЕКТА (КАТАЛОГ И ЗАКАЗЫ)
# ==========================================

class Category(models.Model):
    """Категории услуг/товаров (по заданию нужно не менее 3)"""
    name = models.CharField(max_length=100, verbose_name="Название категории")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
    """Модель товара/услуги"""
    # Связываем товар с категорией
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    name = models.CharField(max_length=100, verbose_name="Наименование")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.FileField(upload_to='products/', verbose_name="Изображение")

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Каталог товаров"
        
    def __str__(self):
        return self.name


class Order(models.Model):
    """Модель заказа для корзины и менеджера"""
    client = models.ForeignKey('auth.User', on_delete=models.CASCADE, verbose_name="Клиент")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    date_ordered = models.DateTimeField(default=datetime.now, verbose_name="Дата заказа")
    status = models.CharField(max_length=50, default='Новый', verbose_name="Статус")

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        
    def __str__(self):
        return f"Заказ {self.id} от {self.client}"

# ==========================================
# РЕГИСТРАЦИЯ В АДМИНКЕ
# ==========================================
admin.site.register(Blog)
admin.site.register(Comment)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Order)