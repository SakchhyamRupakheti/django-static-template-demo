from django.urls import path
import django_app.views
urlpatterns = [
    path('',django_app.views.home)
]
