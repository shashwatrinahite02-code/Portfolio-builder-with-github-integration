from django.contrib import admin
from django.urls import path
from core.views import dashboard, public_portfolio, home
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. The Home Page (http://127.0.0.1:8000/)
    path('', home, name='home'), 
    
    # 2. The Dashboard (http://127.0.0.1:8000/dashboard/)
    path('dashboard/', dashboard, name='dashboard'),
    
    # 3. The Public Portfolio (http://127.0.0.1:8000/portfolio/yourname/)
    path('portfolio/<str:username>/', public_portfolio, name='portfolio'),
    
    # 4. Login/Logout functionality
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]