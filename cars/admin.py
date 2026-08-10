from django.contrib import admin
from cars.models import Car, Brand

class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'brand', 'factory_year', 'model_year', 'value', 'photo',)
    search_fields = ('model', 'brand')


class BrandAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)



admin.site.register(Brand, BrandAdmin)
admin.site.register(Car, CarAdmin)  
