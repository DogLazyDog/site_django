from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=60)
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    office = models.IntegerField()
    description = models.TextField()

    def __str__(self):
        return self.name

# class Event(models.Model):
#     name = models.CharField(max_length=60)
#     data = models.DateTimeField()
#     description = models.TextField()
#     cost = models.DecimalField(max_digits=10, decimal_places=2)

#     def __str__(self):
#         return self.name

class Employee(models.Model):
    name = models.CharField(max_length=60)
    age = models.IntegerField()
    grade = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
    
