from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=60)
    age = models.IntegerField()
    grade = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Event(models.Model):
    name = models.CharField(max_length=60)
    data = models.DateTimeField()
    description = models.TextField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

