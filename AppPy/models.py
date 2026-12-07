from django.db import models

# Create your models here.
class user_details(models.Model):
    USER=models.CharField(max_length=20)
    PHONE=models.IntegerField(max_length=10)
    EMAIL=models.EmailField(max_length=20)
    PASSWORD=models.CharField(max_length=20)
    
        