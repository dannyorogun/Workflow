from django.urls import path
from . import views


urlpatterns = [
    path('project/<int:project_id>/tasks/', views.task_list, name='task_list'),
    path('project/<int:project_id>/tasks/create/', views.task_create, name='task_create'),
    path('project/<int:project_id>/tasks/edit/<int:task_id>/', views.task_edit, name='task_edit'),
    path('project/<int:project_id>/tasks/delete/<int:task_id>/', views.task_delete, name='task_delete'),
    path("<int:pk>/toggle/", views.task_toggle, name="task_toggle"),
    path("my-tasks/", views.my_tasks, name="my_tasks")
]
