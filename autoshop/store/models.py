from django.db import models
from django.urls import reverse


class InStockModel(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(in_stock=True)
    

class Car(models.Model):
    class Status(models.IntegerChoices):
        IN_STOCK = 1, 'В наличии'
        OUT_OF_STOCK = 0, 'Нет в наличии'

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    year = models.PositiveIntegerField()
    price = models.IntegerField()
    slug = models.SlugField(max_length=255, 
                            db_index=True, 
                            verbose_name="URL",
                            blank=True,
                            default='')
    in_stock = models.BooleanField(choices=Status.choices,
                                   default=Status.IN_STOCK)
    objects = models.Manager()
    stock = InStockModel()

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("cars_detail", kwargs={"car_slug": self.slug})
    
    
