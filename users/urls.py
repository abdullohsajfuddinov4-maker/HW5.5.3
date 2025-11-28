from django.urls import path
from .views import register_user, profile
urlpatterns = [
    path('register_user/',register_user),
    path('profile/',profile),
]