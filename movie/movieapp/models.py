from django.db import models

# Create your models here.

class Movie(models.Model):
    tittle=models.CharField(max_length=30)
    director=models.CharField(max_length=30)
    year=models.IntegerField()
    language=models.CharField(max_length=30)
    image=models.ImageField(upload_to="images")
    description=models.TextField()