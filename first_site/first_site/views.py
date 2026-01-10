from django.http import HttpResponse
from django.shortcuts import render
from first_site.models import Employee

def home(request):
    return HttpResponse("<h1>Привет!</h1><p>Добро пожаловать на главную страницу.</p>") 

def employee_info(request):
    return HttpResponse("<p>Здесь будет полезная информация для сотрудников.</p>") 

def employee_id(request, employee_id):
    employee = Employee.objects.get(id=employee_id)

    return render(request, "employee_detail.html", {"employee": employee})

def all_employees(request):
    query = request.GET.get('q')
    if query:
        employees = Employee.objects.filter(name__icontains=query)
    else:
        employees = Employee.objects.all()

    return render(request, "all_employees.html", {"employees": employees})

