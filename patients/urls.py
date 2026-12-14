from django.urls import path
from . import views


urlpatterns = [
        path("patients/", views.patient_list, name="patient_list"),
        path('create/', views.patient_create, name='patient_create'),
        path('store/', views.store_patient, name='store_patient'),
        path('edit/<int:pk>/', views.patient_edit, name='patient_edit'),
        path('update/<int:pk>/', views.update_patient, name='update_patient'),
        path('delete/<int:pk>/', views.delete_patient, name='delete_patient'),
]
