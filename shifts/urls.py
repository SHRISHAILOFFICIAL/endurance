from django.urls import path
from . import views

urlpatterns = [
    path('', views.shift_list, name='shift_list'),
    path('create/', views.shift_create, name='shift_create'),
    path('<int:pk>/', views.shift_detail, name='shift_detail'),
    path('<int:pk>/apply/', views.volunteer_apply, name='volunteer_apply'),
    path('<int:pk>/vol/<int:vol_id>/approve/', views.volunteer_approve, name='volunteer_approve'),
]
