from django.urls import path
from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from app import forms, views
from datetime import datetime
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # --- ГЛАВНЫЕ СТРАНИЦЫ ---
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('links/', views.links, name='links'),
    
    # --- АВТОРИЗАЦИЯ И РЕГИСТРАЦИЯ ---
    path('login/',
         LoginView.as_view
         (
             template_name='app/login.html',
             authentication_form=forms.BootstrapAuthenticationForm,
             extra_context=
             {
                 'title': 'Вход в систему',
                 'year': datetime.now().year,
             }
         ),
         name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path('registration/', views.registration, name='registration'),
    
    # --- БЛОГ И НОВОСТИ ---
    path('blog/', views.blog, name='blog'),
    path('blogpost/<int:parametr>/', views.blogpost, name='blogpost'),
    path('newpost/', views.newpost, name='newpost'),
    
    # --- АДМИНКА ---
    path('admin/', admin.site.urls),

    # =========================================================
    # НОВЫЕ ПУТИ ДЛЯ КУРСОВОГО ПРОЕКТА (КАТАЛОГ И ЗАКАЗЫ)
    # =========================================================
    
    # Страница каталога товаров/услуг
    path('catalog/', views.catalog, name='catalog'),
    
    # Добавление товара в корзину (исправляет вашу ошибку)
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    
    # Страница корзины для Клиента
    path('cart/', views.cart, name='cart'),
    
    # Оформление заказа (перевод из корзины в историю)
    path('checkout/', views.checkout, name='checkout'),
    
    # История заказов для Клиента
    path('my_orders/', views.my_orders, name='my_orders'),
    
    # Управление заказами для Менеджера
    path('orders/', views.orders_manage, name='orders_manage'),
]

# Настройка для отображения картинок в режиме отладки [cite: 1264]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)