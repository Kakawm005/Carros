from django.db.models.signals import pre_save ,post_save, post_delete
from django.db.models import Sum
from django.dispatch import receiver
from cars.models import Car, CarInventory
from openai_api.client import get_car_ai_bio
from dotenv import load_dotenv

load_dotenv()

def inventory_save():
    cars_count = Car.objects.all().count()
    cars_value = Car.objects.aggregate(
        total_value=Sum('value')
    )['total_value']
    if cars_value == None:
        cars_value = 0
    CarInventory.objects.create(
      cars_count = cars_count,
      cars_value = cars_value
    )

@receiver(post_save, sender=Car)
def car_pre_save(sender, instance, **kwargs):
    inventory_save()

@receiver(post_delete, sender=Car)
def car_pre_delete(sender, instance, **kwargs):
    inventory_save()

@receiver(pre_save, sender=Car)
def bio_generate(sender, instance, **kwargs):
    if not instance.bio:
        instance.bio = get_car_ai_bio(instance.model, instance.brand, instance.factory_year)