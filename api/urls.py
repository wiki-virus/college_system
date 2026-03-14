from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (PersonViewSet, DepartmentViewSet, StudentViewSet,
                    FacultyViewSet, CourseViewSet, EnrollmentViewSet,
                    DependentViewSet, DeptLocationViewSet)

router = DefaultRouter()
router.register(r'persons', PersonViewSet)
router.register(r'departments', DepartmentViewSet)
router.register(r'students', StudentViewSet)
router.register(r'faculty', FacultyViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'enrollments', EnrollmentViewSet)
router.register(r'dependents', DependentViewSet)
router.register(r'deptlocations', DeptLocationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]