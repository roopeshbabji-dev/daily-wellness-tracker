from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class DailyWellness(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    water_intake = models.FloatField(help_text="Liters")
    steps = models.IntegerField()
    sleep_hours = models.FloatField()
    calories = models.IntegerField()
    weight = models.FloatField()
    height = models.FloatField(help_text="in cm")
    mood = models.CharField(max_length=50)

    def bmi(self):
        h = self.height / 100
        return round(self.weight/(h*h),2)

    def __str__(self):
        return f"{self.user.username} - {self.date}"