from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=255, db_index=True, unique=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', kwargs={'category_slug': self.slug})

class Tag(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=255, db_index=True, unique=True)

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('tag', kwargs={'tag_slug': self.slug})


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
    category = models.ForeignKey(Category, on_delete=models.PROTECT, null=True)

    tags = models.ManyToManyField(Tag, blank=True, related_name='tags')

    in_stock = models.BooleanField(choices=Status.choices,
                                   default=Status.IN_STOCK)
    objects = models.Manager()
    stock = InStockModel()

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse("cars_detail", kwargs={"car_slug": self.slug})
    

class CarDetails(models.Model):
    car = models.OneToOneField('Car', on_delete=models.CASCADE, related_name='details')
    engine_volume = models.DecimalField(max_digits=3, decimal_places=1)
    horsepower = models.PositiveIntegerField()

    def __str__(self):
        return self.car.name

