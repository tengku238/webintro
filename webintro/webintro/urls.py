from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Auth & Home
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Posting
    path('post/new/', views.create_post_view, name='create_post'),
    
    # Profile URL: xxx/profile/username
    path('profile/<str:username>/', views.profile_view, name='profile'),
]

# Konfigurasi untuk melayani file gambar saat development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)