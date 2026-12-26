from django.db import models

# Create your models here.

class User_Info(models.Model):
    userid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=200)
    mobileno = models.BigIntegerField(unique=True)
    created_at = models.DateField(auto_now=True)

    class Meta:
        db_table = 'logindb'
