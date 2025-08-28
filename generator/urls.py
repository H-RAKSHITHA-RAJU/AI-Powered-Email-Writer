# generator/urls.py (NEW FILE)

from django.urls import path
from . import views

urlpatterns = [
    path('', views.email_writer_view, name='email_writer'),
]