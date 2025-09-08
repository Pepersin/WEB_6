from django.db import models
from django.urls import reverse


class Category(models.Model):
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
    name = models.CharField(
        max_length=100, db_index=True, verbose_name="Название")
    slug = models.SlugField(max_length=255, db_index=True,
                            unique=True, verbose_name="Слаг")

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

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"

    class Status(models.IntegerChoices):
        IN_STOCK = 1, 'В наличии'
        OUT_OF_STOCK = 0, 'Нет в наличии'

    name = models.CharField(max_length=100, verbose_name="Название")
    image = models.ImageField(upload_to='photos/', blank=True, null=True, verbose_name='Изображение')
    description = models.TextField(blank=True, verbose_name="Описание")
    year = models.PositiveIntegerField(verbose_name="Год выпуска")
    price = models.IntegerField(verbose_name="Цена")
    slug = models.SlugField(max_length=255,
                            db_index=True,
                            verbose_name="Слаг",
                            blank=True,
                            default='')
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, null=True, verbose_name="Категория")

    tags = models.ManyToManyField(
        Tag, blank=True, related_name='tags', verbose_name="Теги")

    in_stock = models.BooleanField(choices=tuple(map(lambda x: (bool(
        x[0]), x[1]), Status.choices)), default=Status.IN_STOCK, verbose_name='Статус')
    objects = models.Manager()
    stock = InStockModel()

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("cars_detail", kwargs={"car_slug": self.slug})


class CarDetails(models.Model):
    car = models.OneToOneField(
        'Car', on_delete=models.CASCADE, related_name='details')
    engine_volume = models.DecimalField(max_digits=3, decimal_places=1)
    horsepower = models.PositiveIntegerField()

    def __str__(self):
        return self.car.name
