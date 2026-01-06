from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=50)
    release_year = models.IntegerField()
    rating = models.FloatField()

    def __str__(self):
        return self.title
