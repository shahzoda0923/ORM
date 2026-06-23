from .models import *
from django.http import HttpResponse

def get_employees(request):
    employees = Employees.objects.all()
    employees_list = ''
    for employee in employees:
        employees_list += f"{employee.first_name} {employee.last_name}<br>"
    return HttpResponse(employees_list)

def get_employees_by_department(request, dept_id):
    employees = Employees.objects.filter(department_id=dept_id)
    result = f"Employees in Department {dept_id}:<br>"
    for emp in employees:
        result += f"- {emp.first_name} {emp.last_name} (Job: {emp.job.job_title})<br>"
    return HttpResponse(result)

def get_jobs_by_salary_range(request):
    jobs = Jobs.objects.all()
    result = "Jobs with Salary Ranges:<br>"
    for job in jobs:
        result += f"- {job.job_title}: ${job.min_salary} - ${job.max_salary}<br>"
    return HttpResponse(result)

def get_countries_by_region(request, region_id):
    countries = Countries.objects.filter(region_id=region_id)
    region = Regions.objects.get(region_id=region_id)
    result = f"Countries in {region.region_name}:<br>"
    for country in countries:
        result += f"- {country.country_name}<br>"
    return HttpResponse(result)

def get_employees_with_dependents(request):
    employees = Employees.objects.all()
    result = "Employees with Dependents Count:<br>"
    for emp in employees:
        dep_count = Dependents.objects.filter(employee_id=emp.employee_id).count()
        result += f"- {emp.first_name} {emp.last_name}: {dep_count} dependent(s)<br>"
    return HttpResponse(result)

def get_departments_with_locations(request):
    departments = Departments.objects.select_related('location').all()
    result = "Departments with Locations:<br>"
    for dept in departments:
        location = dept.location
        result += f"- {dept.department_name}: {location.city}, {location.country.country_name}<br>"
    return HttpResponse(result)

def filter_employees_by_salary(request, min_salary):
    employees = [e for e in Employees.objects.all() if int(e.salary) >= min_salary]
    result = f"Employees with salary >= ${min_salary}:<br>"
    for emp in employees:
        result += f"- {emp.first_name} {emp.last_name}: ${emp.salary}<br>"
    return HttpResponse(result)

def get_job_statistics(request):
    jobs = Jobs.objects.all()
    result = "Job Statistics:<br>"
    for job in jobs:
        emp_count = Employees.objects.filter(job_id=job.job_id).count()
        result += f"- {job.job_title}: {emp_count} employee(s)<br>"
    return HttpResponse(result)

