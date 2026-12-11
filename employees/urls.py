
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('employees/', views.employee_list, name='employee_list'),

    path('add-employee/', views.add_employee, name='add_employee'),

    path('edit-employee/<int:id>/', views.edit_employee, name='edit_employee'),

    path('delete-employee/<int:id>/', views.delete_employee, name='delete_employee'),

    path('employee-detail/<int:id>/', views.employee_detail, name='employee_detail'),

    # User Registration
    path('register/', views.register, name='register'),
]
