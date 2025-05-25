from django.shortcuts import render, redirect
from django.http import HttpResponseNotFound, HttpResponse

def index(request):
    # Просто передаем список запчастей в шаблон
    return render(request, 'store/index.html', {'products': products_db})

def product_detail(request, product_id):
    # Ищем товар по id в списке products_db
    product = next((p for p in products_db if p['id'] == product_id), None)
    if not product:
        return HttpResponseNotFound('<h1>Товар не найден</h1>')
    return render(request, 'store/product_detail.html', {'product': product})

def car_category(request, category_name):
    # Фильтруем список машин по категории
    products = [car for car in categories_db if car['category'] == category_name.lower()]
    context = {
        'category_name': category_name.capitalize(),
        'products': products,
    }
    return render(request, 'store/category_products.html', context)

def car_brands(request):
    # Список брендов автомобилей (можно сделать глобальной переменной тоже)
    car_brands = ['BMW', 'Audi', 'Tesla', 'Ford', 'Mercedes']
    return render(request, 'store/car_brands.html', {'car_brands': car_brands})

def car_detail(request, car_name):
    # Получаем информацию о машине из словаря
    car = cars_info_db.get(car_name.lower())
    if not car:
        return HttpResponseNotFound('<h1>Машина не найдена</h1>')
    return render(request, 'store/car_detail.html', {'car': car})

def parts_category(request, category_name):
    allowed_categories = ['engine', 'brakes', 'suspension', 'filters']
    if category_name.lower() not in allowed_categories:
        return redirect('all_parts')
    return HttpResponse(f"Категория запчастей: {category_name.capitalize()}")

def all_parts(request):
    available_parts = ['Engine', 'Brakes', 'Suspension', 'Filters']
    context = {
        'available_parts': available_parts,
        'message': "Пожалуйста, выберите одну из доступных категорий запчастей."
    }
    return render(request, 'store/all_parts.html', context)

def part_detail(request, part_type):
    available_parts = ['engine', 'brakes', 'suspension', 'filters']
    if part_type.lower() not in available_parts:
        return redirect('all_parts')
    return HttpResponse(f"Информация о запчасти: {part_type.capitalize()}")

def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена :(</h1>')


# Список запчастей
products_db = [
    {
        'id': 1,
        'title': 'Двигатель V8',
        'desc': 'Мощный и надёжный двигатель для спортивных автомобилей.',
        'detailed_desc': (
            "Этот двигатель V8 — настоящее сердце спортивного автомобиля, обеспечивающее впечатляющую мощность и динамику. "
            "Изготовлен из высокопрочных материалов с использованием современных технологий, что гарантирует долговечность и надежность в любых условиях эксплуатации. "
            "Благодаря улучшенной системе охлаждения и оптимизированному топливному впрыску достигается максимальная эффективность и экономия топлива.\n\n"
            "Идеально подходит для тюнинга и повышения производительности вашего автомобиля. "
            "Гарантия производителя — 3 года, при условии соблюдения рекомендаций по обслуживанию. "
            "Наши специалисты готовы помочь с установкой и последующим сервисом."
        ),
        'category': 'Запчасти',
        'price': 'от 250 000 ₽',
        'warranty': '3 года'
    },
    {
        'id': 2,
        'title': 'Аккумулятор Bosch S5',
        'desc': 'Высококачественный аккумулятор 70Ah, 640A. Гарантия 4 года.',
        'detailed_desc': (
            "Аккумулятор Bosch S5 — эталон качества и надежности среди автомобильных аккумуляторов. "
            "Обеспечивает высокую пусковую мощность 640А и ёмкость 70Ah, что гарантирует уверенный старт двигателя даже при экстремальных погодных условиях. "
            "Технология AGM (Absorbent Glass Mat) обеспечивает длительный срок службы и устойчивость к вибрациям.\n\n"
            "Идеален для автомобилей с высоким энергопотреблением и множеством дополнительных систем. "
            "Гарантия — 4 года, подтверждённая сертификатами качества. "
            "Рекомендуется регулярное техническое обслуживание для максимальной производительности."
        ),
        'category': 'Электрооборудование',
        'price': 'от 12 000 ₽',
        'warranty': '4 года'
    },
    {
        'id': 3,
        'title': 'Тормозные колодки Brembo',
        'desc': 'Керамические тормозные колодки премиум-класса. Уменьшенное пылеобразование.',
        'detailed_desc': (
            "Тормозные колодки Brembo — выбор профессионалов и автолюбителей, стремящихся к максимальной безопасности и комфорту на дороге. "
            "Изготовлены из керамического композита премиум-класса, который обеспечивает стабильное торможение при любых нагрузках и условиях, а также снижает уровень пыли и шума.\n\n"
            "Отличаются длительным сроком службы и устойчивостью к высоким температурам, что минимизирует износ тормозной системы. "
            "Гарантия — 2 года. "
            "Рекомендуются для установки на спортивные и городские автомобили для повышения эффективности и безопасности."
        ),
        'category': 'Тормозная система',
        'price': 'от 8 000 ₽',
        'warranty': '2 года'
    }
]

# Список категорий машин
categories_db = [
    {'id': 1, 'title': 'BMW 3 Series', 'desc': 'Комфортный седан с мощным двигателем', 'category': 'sedan'},
    {'id': 2, 'title': 'Audi A4', 'desc': 'Стильный и экономичный седан', 'category': 'sedan'},
    {'id': 3, 'title': 'Volkswagen Golf', 'desc': 'Компактный и удобный хэтчбэк', 'category': 'hatchback'},
    {'id': 4, 'title': 'Subaru Outback', 'desc': 'Практичный универсал для всей семьи', 'category': 'wagon'},
    {'id': 5, 'title': 'Ford Mustang', 'desc': 'Спортивное купе с мощным мотором', 'category': 'coupe'},
    {'id': 6, 'title': 'Mazda MX-5', 'desc': 'Лёгкий и манёвренный кабриолет', 'category': 'convertible'},
]

# Словарь с машинами для деталей по брендам
cars_info_db = {
    'bmw': {
        'model': 'BMW X5',
        'desc': 'Кроссовер премиум-класса с мощным двигателем и современными технологиями.',
        'price': 'от 4 000 000 ₽',
        'features': ['4WD', '300 л.с.', 'Автоматическая коробка', 'Кожаный салон']
    },
    'audi': {
        'model': 'Audi A6',
        'desc': 'Стильный бизнес-седан с отличной управляемостью и комфортом.',
        'price': 'от 3 500 000 ₽',
        'features': ['Передний привод', '250 л.с.', 'Автоматическая коробка', 'Мультимедиа система']
    },
    'tesla': {
        'model': 'Tesla Model 3',
        'desc': 'Электромобиль с автопилотом и долгим запасом хода.',
        'price': 'от 3 000 000 ₽',
        'features': ['Электродвигатель', 'Автопилот', 'Запас хода 500 км', 'Большой сенсорный экран']
    },
}
