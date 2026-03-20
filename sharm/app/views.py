from django.shortcuts import render, redirect
from django.http import HttpRequest
from datetime import datetime
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model

# Импорты ваших моделей и форм
from .models import Blog, Comment, Product, Order
from .forms import CommentForm, BlogForm

def home(request):
    """Главная страница с 3 последними новостями"""
    assert isinstance(request, HttpRequest)
    last_news = Blog.objects.order_by('-posted')[:3] 
    return render(
        request,
        'app/index.html',
        {
            'title': 'Главная - Парикмахерская "Шарм"',
            'last_news': last_news,
            'year': datetime.now().year,
        }
    )

def contact(request):
    assert isinstance(request, HttpRequest)
    return render(request, 'app/contact.html', {
        'title': 'Контакты',
        'message': 'Наши контакты',
        'year': datetime.now().year,
    })

def about(request):
    assert isinstance(request, HttpRequest)
    return render(request, 'app/about.html', {
        'title': 'О нас',
        'message': 'Парикмахерская "Шарм" - ваш стиль и красота!',
        'year': datetime.now().year,
    })

def links(request):
    assert isinstance(request, HttpRequest)
    return render(request, 'app/links.html', {
        'title': 'Полезные ресурсы',
        'year': datetime.now().year,
    })

def registration(request):
    """Регистрация пользователя"""
    assert isinstance(request, HttpRequest)
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = datetime.now()
            reg_f.save()
            return redirect('home')
    else:
        regform = UserCreationForm()
    return render(request, 'app/registration.html', {
        'regform': regform,
        'title': 'Регистрация',
        'year': datetime.now().year,
    })

def blog(request):
    """Список всех новостей"""
    assert isinstance(request, HttpRequest)
    posts = Blog.objects.order_by('-posted')
    return render(request, 'app/blog.html', {
        'title': 'Новости',
        'posts': posts,
        'year': datetime.now().year,
    })

def blogpost(request, parametr):
    """Полная статья и комментарии"""
    assert isinstance(request, HttpRequest)
    post_1 = Blog.objects.get(id=parametr)
    comments = Comment.objects.filter(post=parametr)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user
            comment_f.date = datetime.now()
            comment_f.post = post_1
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()
    return render(request, 'app/blogpost.html', {
        'post_1': post_1,
        'comments': comments,
        'form': form,
        'year': datetime.now().year,
    })

@login_required
def newpost(request):
    """Добавление статьи администратором"""
    if not request.user.is_superuser:
        return redirect('home')
    if request.method == "POST":
        blogform = BlogForm(request.POST, request.FILES)
        if blogform.is_valid():
            blog_f = blogform.save(commit=False)
            blog_f.posted = datetime.now()
            blog_f.save()
            return redirect('blog')
    else:
        blogform = BlogForm()
    return render(request, 'app/newpost.html', {
        'blogform': blogform,
        'title': 'Добавить статью',
        'year': datetime.now().year,
    })

# --- НОВЫЕ ФУНКЦИИ ДЛЯ КУРСОВОЙ (ИСПРАВЛЯЮТ ВАШУ ОШИБКУ) ---

def catalog(request):
    """Каталог услуг"""
    products = Product.objects.all()
    return render(request, 'app/catalog.html', {
        'title': 'Наши услуги и товары',
        'products': products,
        'year': datetime.now().year,
    })

@login_required
def add_to_cart(request, product_id):
    """Добавление в корзину (создание заказа 'В корзине')"""
    product = Product.objects.get(id=product_id)
    Order.objects.create(client=request.user, product=product, status='В корзине')
    return redirect('cart')

@login_required
def cart(request):
    """Просмотр корзины"""
    orders = Order.objects.filter(client=request.user, status='В корзине')
    total_price = sum([order.product.price for order in orders])
    return render(request, 'app/cart.html', {
        'title': 'Моя корзина',
        'orders': orders,
        'total_price': total_price,
        'year': datetime.now().year,
    })

@login_required
def checkout(request):
    """Оформление заказа (смена статуса на 'Оформлен')"""
    orders = Order.objects.filter(client=request.user, status='В корзине')
    for order in orders:
        order.status = 'Оформлен'
        order.date_ordered = datetime.now()
        order.save()
    return redirect('my_orders')

@login_required
def my_orders(request):
    """История заказов клиента"""
    orders = Order.objects.filter(client=request.user).exclude(status='В корзине').order_by('-date_ordered')
    return render(request, 'app/my_orders.html', {
        'title': 'История моих заказов',
        'orders': orders,
        'year': datetime.now().year,
    })

@user_passes_test(lambda u: u.is_staff and not u.is_superuser)
def orders_manage(request):
    """Панель менеджера: отображаем всё, что уже оформлено клиентами"""
    assert isinstance(request, HttpRequest)
    
    # Мы берем ВСЕ заказы из базы, КРОМЕ тех, что еще лежат в корзинах
    all_orders = Order.objects.exclude(status='В корзине').order_by('-date_ordered')
    
    return render(
        request, 
        'app/orders.html', 
        {
            'title': 'Управление заказами клиентов',
            'orders': all_orders, # Передаем этот список в шаблон
            'year': datetime.now().year,
        }
    )