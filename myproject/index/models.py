from django.db import models
from datetime import date

# Create your models here.


class Worker(models.Model):
    name = models.CharField(max_length=25, blank=False)
    surname = models.CharField(max_length=50, blank=False)
    salary = models.IntegerField(default=0)

    def __str__(self) -> str:
        return f'{self.surname} {self.name}'


class Client(models.Model):
    name = models.CharField(max_length=25, blank=False)
    surname = models.CharField(max_length=50, blank=False)
    patronymic = models.CharField(max_length=50, blank=False)
    birth_date = models.DateField()

    def age(self) -> int:
        today = date.today()
        return today.year - self.birth_date.year - (
            (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )

    def __str__(self) -> str:
        return f'{self.surname} {self.name} {self.patronymic}'