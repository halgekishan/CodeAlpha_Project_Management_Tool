from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='boards/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    path('project/<int:project_pk>/add-board/', views.add_board, name='add_board'),
    path('project/<int:project_pk>/add-member/', views.add_member, name='add_member'),
    path('board/<int:board_pk>/add-task/', views.add_task, name='add_task'),
    path('task/<int:task_pk>/move/', views.move_task, name='move_task'),
    path('task/<int:task_pk>/', views.task_detail, name='task_detail'),
]
