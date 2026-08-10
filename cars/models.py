from django.db import models


class Brand(models.Model):
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=200)
    
    def __str__(self):
        return self.nome


class Car(models.Model):
    id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=200)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='car_brand')
    factory_year = models.IntegerField()
    model_year = models.IntegerField()
    plate = models.CharField(max_length=10)
    value = models.FloatField()
    photo = models.ImageField(upload_to='cars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.model


class CarInventory(models.Model):
    cars_count = models.IntegerField()
    cars_value = models.FloatField()
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at', '-cars_count']

    def __str__(self):
        return f'{self.cars_count} - {self.cars_value}'