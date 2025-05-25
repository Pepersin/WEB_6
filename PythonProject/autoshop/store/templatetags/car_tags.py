from django import template

register = template.Library()

@register.inclusion_tag('store/list_categories.html')
def show_car_categories():
    categories = [
        {'slug': 'sedan', 'name': 'Седан'},
        {'slug': 'hatchback', 'name': 'Хэтчбэк'},
        {'slug': 'wagon', 'name': 'Универсал'},
        {'slug': 'coupe', 'name': 'Купе'},
        {'slug': 'convertible', 'name': 'Кабриолет'},
    ]
    return {'categories': categories}
