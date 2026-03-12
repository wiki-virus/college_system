from rest_framework import serializers
from .models import Department, Course, Student

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['dept_id', 'name', 'manager']

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_id', 'title', 'credits', 'prerequisites']

class StudentSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='person.name', read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = Student
        fields = ['person_id', 'name', 'gpa', 'dob', 'department_name']