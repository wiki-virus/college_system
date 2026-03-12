from django.db import models

class Person(models.Model):
    ssn = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=100)
    address = models.TextField()

    def __str__(self):
        return self.name

class Department(models.Model):
    dept_id = models.CharField(max_length=10, primary_key=True)
    name = models.CharField(max_length=100)
    manager = models.ForeignKey('Faculty', on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_departments')

    def __str__(self):
        return self.name

class Student(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE, primary_key=True)
    gpa = models.DecimalField(max_digits=3, decimal_places=2)
    dob = models.DateField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f"Student: {self.person.name}"

class Faculty(models.Model):
    person = models.OneToOneField(Person, on_delete=models.CASCADE, primary_key=True)
    rank = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f"Faculty: {self.person.name}"

class Course(models.Model):
    course_id = models.CharField(max_length=10, primary_key=True)
    title = models.CharField(max_length=100)
    credits = models.IntegerField()
    prerequisites = models.ManyToManyField('self', symmetrical=False, blank=True)

    def __str__(self):
        return self.title

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    grade = models.CharField(max_length=2, blank=True, null=True)

    class Meta:
        unique_together = (('student', 'course'),)

class Dependent(models.Model):
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    relation = models.CharField(max_length=50)

    class Meta:
        unique_together = (('faculty', 'name'),)

class DeptLocation(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    location = models.CharField(max_length=100)

    class Meta:
        unique_together = (('department', 'location'),)