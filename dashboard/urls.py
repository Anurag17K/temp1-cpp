from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.waste_list, name='waste_list'),
    path('add/', views.waste_create, name='waste_create'),
    path('edit/<int:pk>/', views.waste_update, name='waste_update'),
    path('delete/<int:pk>/', views.waste_delete, name='waste_delete'),
    path('signup/', views.signup, name='signup'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]
