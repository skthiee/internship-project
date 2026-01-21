from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    skills = models.TextField()
    location = models.CharField(max_length=100)
    category = models.CharField(max_length=50)  # General / SC / ST / OBC
    is_rural = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Internship(models.Model):
    company_name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    required_skills = models.TextField()
    location = models.CharField(max_length=100)
    capacity = models.IntegerField()

    def __str__(self):
        return f"{self.company_name} - {self.role}"
