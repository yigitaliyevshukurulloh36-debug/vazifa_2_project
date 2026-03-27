"""
URL configuration for vazifa_2 project.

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
from django.urls import path


from django.http import HttpResponse, HttpRequest

def index(request: HttpRequest) -> HttpResponse:
    return HttpResponse("<h1 style='color: blue; text-align: center;font-size: 60px; font-family: arial; text-shadow: -10px 10px 9px;'>Salom dunyo!</h1>")

def salom(request: HttpRequest) -> HttpResponse:
    return HttpResponse("<h1 style='color: red; text-align: center;font-size: 60px; font-family: arial; text-shadow: -10px 10px 9px;'>Assalomu alekum bu bizning keyingi sahifamiz ! Xush kelibsiz</h1>")

def alik(request: HttpRequest) -> HttpResponse:
    return HttpResponse ("<h1 style='color: orange; text-align: center;font-size: 60px; font-family: arial; text-shadow: -10px 10px 9px;'>Yana bir bizning sahifamiz !</h1>")

def text(request: HttpRequest) -> HttpResponse:
    return HttpResponse("<h1 style='color: purple; text-align: center;font-size: 20px; font-family: arial; text-shadow: -10px 10px 9px;'>Bu bizning matn sahifamiz !</h1> <textarea style='color: purple; text-align: center;font-size: 20px; font-family: arial; text-shadow: -10px 10px 9px;' name='text' rows='10' cols='30' placeholder='Bu yerga matn yozing...'></textarea>")

def ustoz(request: HttpRequest) -> HttpResponse:
    return HttpResponse("<h1 style='color: green; text-align: center;font-size: 70px; font-family: arial; text-shadow: -10px 10px 9px;'>Ustoz qo'limdan kelgani shu bo'ldi😔 !</h1> ")


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('salom/', salom),
    path('alik/', alik),
    path('text/', text),
    path('ustoz/', ustoz),
]
