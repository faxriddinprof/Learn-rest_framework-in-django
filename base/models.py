from django.db import models

# Create your models here.



class Advocates(models.Model):
    username = models.CharField(max_length=100, unique=True)
    bio= models.TextField(blank=True, null=True)
    def __str__(self):  
        return self.username