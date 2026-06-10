from django.db import models

# Create your models here.


class Post(models.Model):
    title = models.CharField(max_length=400)
    bio = models.CharField(max_length=400)

class User(models.Model):
    name =  models.CharField(max_length=200)
    surname = models.CharField(max_length=300)
    age = models.IntegerField()
    username = models.CharField(max_length=300)
