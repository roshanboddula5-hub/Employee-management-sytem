
from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Employee
from .forms import EmployeeForm


# Dashboard
@login_required
def dashboard(request):
    total_employees = Employee.objects.count()

    active_employees = Employee.objects.filter(
        is_active=True
    ).count()

    inactive_employees = Employee.objects.filter(
        is_active=False
    ).count()

    return render(request, 'employees/dashboard.html', {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees
    })


# Employee List with Search, Filter and Pagination
@login_required
def employee_list(request):
    search = request.GET.get('search', '')
    department = request.GET.get('department', '')

    employees = Employee.objects.all()

    # Search employees
    if search:
        employees = employees.filter(
            name__icontains=search
        ) | employees.filter(
            email__icontains=search
        ) | employees.filter(
            department__icontains=search
        ) | employees.filter(
            designation__icontains=search
        )

    # Department filter
    if department:
        employees = employees.filter(department=department)

    # Get unique departments
    departments = Employee.objects.values_list(
        'department', flat=True
    ).distinct()

    # Pagination: 10 employees per page
    paginator = Paginator(employees, 10)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'employees/employee_list.html', {
        'employees': page_obj,
        'page_obj': page_obj,
        'search': search,
        'department': department,
        'departments': departments
    })


# Add Employee
@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employees/add_employee.html', {
        'form': form
    })


# Edit Employee
@login_required
def edit_employee(request, id):
    employee = Employee.objects.get(id=id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/edit_employee.html', {
        'form': form
    })


# Delete Employee
@login_required
def delete_employee(request, id):
    employee = Employee.objects.get(id=id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employees/delete_employee.html', {
        'employee': employee
    })


# Employee Detail / Profile
@login_required
def employee_detail(request, id):
    employee = Employee.objects.get(id=id)

    return render(request, 'employees/employee_detail.html', {
        'employee': employee
    })

# User Registration
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {
        'form': form
    })