from django.contrib import admin
from .models import Person, Department, Student, Faculty, Course, Enrollment, Dependent, DeptLocation

# Register your models here so they show up in the Django admin panel
admin.site.register(Person)
admin.site.register(Department)
admin.site.register(Student)
admin.site.register(Faculty)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Dependent)
admin.site.register(DeptLocation)