from django.db import models

# Create your models here.
class EVChargingLocation(models.Model):
    station_name = models.CharField(max_length=200)
    latitude = models.FloatField()
    longitude = models.FloatField()