from django.urls import path
from .views import *

app_name = 'tasks'

urlpatterns = [
    path('home/', home, name="home"),
    path('delete/<uuid:task_id>/',delete_task, name="delete"),
    path('toggle/<uuid:task_id>/', toggle_task, name="toggle"),
]
