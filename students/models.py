from django.db import models

# This defines a "Student" table in the database
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

# dont skip this fnow

    def __str__(self):
        return self.name + " - " + str(self.age)

   