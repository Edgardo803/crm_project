from django.urls import path
from . import views

urlpatterns = [
    path('', views.client_list, name='client_list'),
    path('client/<int:pk>/', views.client_detail, name='client_detail'),
    path('client/new/', views.client_create, name='client_create'),
    path('client/<int:pk>/edit/', views.client_update, name='client_update'),
    path('client/<int:pk>/delete/', views.client_delete, name='client_delete'),
    path('client/<int:pk>/interaction/', views.add_interaction, name='add_interaction'),
    path('export/csv/', views.export_clients_csv, name='export_clients_csv'),
    path('dashboard/', views.dashboard_stats, name='dashboard_stats'),
]