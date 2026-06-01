from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    height = models.FloatField()  # cm
    weight = models.FloatField()  # kg

    def bmr(self):
        if self.gender == "Male":
            return 66.47 + (13.75 * self.weight) + (5.003 * self.height) - (6.755 * self.age)
        else:
            return 655.1 + (9.563 * self.weight) + (1.850 * self.height) - (4.676 * self.age)


class FoodEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    calories = models.FloatField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.item_name