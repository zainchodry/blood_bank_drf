from django.db import models
from accounts.models import User

class BloodGroup(models.Model):
    name = models.CharField(max_length=5, unique=True)

    def __str__(self):
        return self.name


class BloodStock(models.Model):
    blood_group = models.ForeignKey(BloodGroup, on_delete=models.CASCADE)
    units = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.blood_group.name} - {self.units} units"
