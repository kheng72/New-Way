from django.urls import path
from . import views

urlpatterns = [
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('checkin/<uuid:token>/', views.qr_checkin, name='qr_checkin'),
    path('export/<int:session_id>/', views.export_csv, name='export_csv'),
]
