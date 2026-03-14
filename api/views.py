from rest_framework import viewsets
from .models import Person, Department, Student, Faculty, Course, Enrollment, Dependent, DeptLocation
from .serializers import (PersonSerializer, DepartmentSerializer, StudentSerializer,
                          FacultySerializer, CourseSerializer, EnrollmentSerializer,
                          DependentSerializer, DeptLocationSerializer)

class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.all()
    serializer_class = PersonSerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.all()
    serializer_class = FacultySerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

class DependentViewSet(viewsets.ModelViewSet):
    queryset = Dependent.objects.all()
    serializer_class = DependentSerializer

class DeptLocationViewSet(viewsets.ModelViewSet):
    queryset = DeptLocation.objects.all()
    serializer_class = DeptLocationSerializer