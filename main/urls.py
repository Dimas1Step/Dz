from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', views.index, name='home'),
    path('product/<id>/', views.product_page, name='product_page'),
    path('cart/', views.cart_view, name='cart'), 
    path('add-to-cart/<id>/', views.add_to_cart, name='add_to_cart'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
