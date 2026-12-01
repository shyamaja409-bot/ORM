from django.db import models
from django.contrib import admin
class swiggy(models.Model):
    fno=models.IntegerField()
    fname=models.CharField(max_length=100)
    price=models.IntegerField()
    rating=models.FloatField()

class swiggyAdmin(admin.ModelAdmin):
    list_display=('fno','fname','price','rating')