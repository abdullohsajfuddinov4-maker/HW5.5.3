from django.urls import path
from .views import list_tasks,create_task
urlpatterns = [
    path('list_tasks/',list_tasks),
    path('create_task/',create_task),
]