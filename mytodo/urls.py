from django.urls import path
from .import views

urlpatterns = [
    path('todo-list',views.todo_list,name='todo_list'),
]