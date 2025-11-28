from django.urls import path
from .views import list_categories,create_category

urlpatterns = [
    path('list_categories/',list_categories),
    path('create_category/',create_category)
]