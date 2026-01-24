from django.db import models

import uuid

# Create your models here.

class Classroom(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=50)
    section=models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name} - {self.section}"
    

class Student(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    classroom=models.ForeignKey(Classroom,on_delete=models.CASCADE)

    def __str__(self):
        return self.name
