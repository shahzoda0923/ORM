from .views import *
from django.urls import path

urlpatterns = [
    path('employees/', get_employees),
    path('employees/department/<int:dept_id>/', get_employees_by_department),
    path('jobs/salary/', get_jobs_by_salary_range),
    path('countries/region/<int:region_id>/', get_countries_by_region),
    path('employees/dependents/', get_employees_with_dependents),
    path('departments/locations/', get_departments_with_locations),
    path('employees/salary/<int:min_salary>/', filter_employees_by_salary),
    path('jobs/statistics/', get_job_statistics),
]
