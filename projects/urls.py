from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.projects_view, name='projects'),
    path('<int:pk>/', views.project_detail, name='project-detail'),
    path('<int:pk>/createtask/', views.create_task, name='create-task'),
    path('createproject/', views.create_project, name='create-project'),
]
