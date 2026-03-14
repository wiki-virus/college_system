from rest_framework import serializers
from .models import Person, Department, Student, Faculty, Course, Enrollment, Dependent, DeptLocation

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = '__all__'

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='person.name', read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)
    class Meta:
        model = Student
        fields = ['person_id', 'name', 'gpa', 'dob', 'department_name']

class FacultySerializer(serializers.ModelSerializer):
    name = serializers.CharField(source='person.name', read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)
    class Meta:
        model = Faculty
        fields = ['person_id', 'name', 'rank', 'salary', 'department_name']

class EnrollmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.person.name', read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)
    class Meta:
        model = Enrollment
        fields = ['id', 'student_name', 'course_title', 'grade']

class DependentSerializer(serializers.ModelSerializer):
    faculty_name = serializers.CharField(source='faculty.person.name', read_only=True)
    class Meta:
        model = Dependent
        fields = ['id', 'faculty_name', 'name', 'relation']

class DeptLocationSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    class Meta:
        model = DeptLocation
        fields = ['id', 'department_name', 'location']