menu = [
    {'title': "AutoVibe", 'url_name': 'home'},
    {'title': 'Автомобили', 'url_name': 'cars'},
    {'title': 'Отзывы', 'url_name': 'feedback'},
    {'title': "Добавить автомобиль", 'url_name': 'add_car'},
    #{'title': "Загрузка файла", 'url_name': 'download'},
]


class DataMixin:
    title_page = None
    extra_context = {}
    paginate_by = 3

    def __init__(self):
        if self.title_page:
            self.extra_context['title'] = self.title_page
        if 'menu' not in self.extra_context:
            self.extra_context['menu'] = menu

    def get_mixin_context(self, context, **kwargs):
        if self.title_page:
            context['title'] = self.title_page
        context['menu'] = menu
        context['cat_selected'] = None
        context.update(kwargs)
        return context
