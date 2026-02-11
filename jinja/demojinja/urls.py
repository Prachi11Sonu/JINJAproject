from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [

    path("django/",views.django_page,name="django_page"),
    path("jinja/",views.jinja_page,name="jinja_page"),
]