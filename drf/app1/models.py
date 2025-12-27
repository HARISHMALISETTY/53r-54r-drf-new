from django.db import models

# Create your models here.
class Songs(models.Model):
    song_name=models.CharField(max_length=500)
    song_duration=models.IntegerField()
    singer=models.CharField(max_length=500)

class Users(models.Model):
    user_name=models.CharField(max_length=100)
    user_city=models.CharField(max_length=50)