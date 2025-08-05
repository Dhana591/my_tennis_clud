"""
URL configuration for my_tennis_clud project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),  # ✅ Only once
    path('members/', include('members.urls')),
    path('', include('django.contrib.auth.urls')), # optional if you want /members/
    path('', include('members.urls')),  # makes your homepage load from members app

    # Auth routes
    path('accounts/', include('django.contrib.auth.urls')),  # includes login, logout, password_change, etc.

    # Optional: If you want to override default login/logout templates
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
