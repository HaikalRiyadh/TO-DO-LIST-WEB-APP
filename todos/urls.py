
from django.urls import path
from . import views

app_name = 'todos'
urlpatterns = [
    path('', views.project_list, name='list'),
    path('add/', views.project_create, name='add'),
    path('<int:pk>/edit/', views.project_update, name='edit'),
    path('<int:pk>/delete/', views.project_delete, name='delete'),
    path('<int:pk>/toggle/', views.project_toggle, name='toggle'),
]
