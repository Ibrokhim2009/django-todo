from .views import *
from django.urls import path


urlpatterns = [
    path("", index, name="home"),
    path('delete/<int:id>',delete, name='delete')
]
