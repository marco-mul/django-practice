"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include # Import the include function (not done automatically)
from register import views as v # Import the views from the register app (not done automatically)

urlpatterns = [
    path('admin/', admin.site.urls),
    path("register/", v.register, name="register"), # Include the URL patterns from the register app (not done automatically)
    path('', include("thisismynewapp.urls")), # Include the URL patterns from the thisismynewapp app (not done automatically)
    path('', include("django.contrib.auth.urls")), # Include the URL patterns for authentication (not done automatically)
]
