from django.db import models

from django.contrib.auth.models import User

class Movie(models.Model):

    movie_name = models.CharField(max_length=100)

    language = models.CharField(max_length=100)

    director = models.CharField(max_length=100)

    genre = models.CharField(max_length=100) 

class Review(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    movie = models.ForeignKey(Movie,on_delete=models.CASCADE)

    comment = models.TextField()

    rating = models.IntegerField(default=0,choices=[(i,i) for i in range(1,6)])
