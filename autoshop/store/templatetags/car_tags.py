from django import template
from django.db.models import Count
from store.models import Tag, Category
import store.views as views

register = template.Library()


@register.simple_tag()
def get_categories():
    return views.cats_dv


@register.inclusion_tag('store/list_categories.html')
def show_categories(category_selected_id=0):
    categories = Category.objects.annotate(total=Count("car")).filter(total__gt=0)

    return {"categories": categories, "category_selected_id": category_selected_id}


@register.inclusion_tag('store/list_tags.html')
def show_all_tags():
    return {"tags": Tag.objects.annotate(total=Count("tags")).filter(total__gt=0)}

