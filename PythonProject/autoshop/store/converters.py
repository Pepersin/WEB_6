class CarConverter:
    allowed_brands = ['bmw', 'audi', 'tesla']
    regex = '|'.join(allowed_brands)  # только эти марки

    def to_python(self, value):
        # Преобразуем значение в нижний регистр
        return value.lower()

    def to_url(self, value):
        # Преобразуем значение в нижний регистр для URL
        return value.lower()
