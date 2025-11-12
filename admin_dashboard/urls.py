from django.urls import path
from .views import report, export_csv

urlpatterns = [
    path('', report, name='dashboard_report'),
    path('export/', export_csv, name='dashboard_export'),
]
