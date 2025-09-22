from django.urls import path
# from .views import list_tasks, add_task, delete_task
from . import views as v
urlpatterns=[
    path('',v.list_tasks,name='list_tasks'),
    path('add_task/',v.add_task,name='add_task'),
    path('delete/<int:task_id>/', v.delete_task, name='delete_task'),
    path('complete/<int:task_id>/', v.complete_task, name='complete_task'),
]