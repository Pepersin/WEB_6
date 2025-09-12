
from django.contrib import admin, messages
from django.utils.safestring import mark_safe
from store.models import Car, CarDetails, Category, Comment, Feedback, Like, Tag


class PowerFilter(admin.SimpleListFilter):
    title = 'Мощность'
    parameter_name = 'power'

    def lookups(self, request, model_admin):
        powers = CarDetails.objects.values_list(
            'horsepower', flat=True).distinct()
        return [(powh, powh) for powh in powers if powh]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(details__horsepower=self.value())
        return queryset


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'has_image', 'category', 'year', 'price',
                    'in_stock', 'count_tags', 'brief_info')
    list_display_links = ('id',)
    ordering = ['in_stock', 'name']
    list_editable = ('name', 'category', 'price', 'in_stock')
    list_per_page = 3
    actions = ['set_in_stock', 'set_out_of_stock']

    search_fields = ['name__startswith', 'category__name']

    list_filter = ['category__name', 'in_stock', PowerFilter]

    fields = ('name', 'has_image', 'image', 'year',
              'price', 'slug', 'category', 'tags')
    filter_horizontal = ['tags']
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ['has_image']

    @admin.display(description='Изображение')
    def has_image(self, car: Car):
        if car.image:
            return mark_safe(f"<img src='{car.image.url}' width=50>")
        return "Без фото"

    @admin.display(description='Количество тегов')
    def count_tags(self, car: Car):
        return car.tags.count()

    @admin.display(description="Краткое описание")
    def brief_info(self, car: Car):
        return f"Описание {len(car.description)} символов."

    @admin.action(description="Отметить выбранные Автомобили как 'В наличии'")
    def set_in_stock(self, request, queryset):
        count = queryset.update(in_stock=Car.Status.IN_STOCK)
        self.message_user(request, f'Изменено {count} записи(ей)')

    @admin.action(description="Отметить выбранные Автомобили как 'Нет в наличии'")
    def set_out_of_stock(self, request, queryset):
        count = queryset.update(in_stock=Car.Status.OUT_OF_STOCK)
        self.message_user(
            request, f'Изменено {count} записи(ей)', messages.WARNING)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'car', 'user', 'text')
    list_display_links = ('id', 'car', 'user', 'text')


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('id', 'car', 'user')
    list_display_links = ('id', 'car', 'user')


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'rating', 'text', 'created_at')
    list_display_links = ('id', 'user')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'text')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    list_display_links = ('id', 'name')
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)
    ordering = ('name',)
