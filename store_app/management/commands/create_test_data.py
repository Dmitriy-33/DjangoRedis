from django.core.management.base import BaseCommand
from faker import Faker
from store_app.models import Category, Product

class Command(BaseCommand):
    help = 'Создаёт тестовые данные: 3 категории и по 5 продуктов для каждой'

    def handle(self, *args, **options):
        fake = Faker('ru_RU')
        Faker.seed(42)

        # Создаём категории
        categories_data = [
            {'name': 'Книги', 'description': 'Художественная и научная литература'},
            {'name': 'Электроника', 'description': 'Смартфоны, ноутбуки, гаджеты'},
            {'name': 'Одежда', 'description': 'Модная одежда для всех возрастов'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories.append(category)
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Создана категория: {category.name}')
                )
            else:
                self.stdout.write(
                    f'Категория уже существует: {category.name}'
                )

        # Создаём продукты для каждой категории
        for category in categories:
            self.stdout.write(f'\nСоздаём продукты для категории: {category.name}')

            for i in range(5):
                product_name = self._generate_product_name(category.name, fake)
                Product.objects.create(
                    name=product_name,
                    description=fake.text(max_nb_chars=500),
                    price=fake.pydecimal(
                        left_digits=4,
                        right_digits=2,
                        positive=True,
                        min_value=10,
                        max_value=9999
                    ),
                    category=category
                )
                self.stdout.write(f'  Создан продукт: {product_name}')

        self.stdout.write(
            self.style.SUCCESS('Тестовые данные успешно созданы!')
        )

    def _generate_product_name(self, category_name, fake):
        """Генерирует реалистичное название продукта в зависимости от категории"""
        if category_name == 'Книги':
            return f'{fake.catch_phrase()} {fake.word()} {fake.last_name()}'
        elif category_name == 'Электроника':
            brands = ['Samsung', 'Apple', 'Xiaomi', 'Sony', 'LG', 'Huawei']
            devices = ['смартфон', 'планшет', 'ноутбук', 'наушники', 'телевизор']
            return f'{fake.random_element(brands)} {fake.random_element(devices)} {fake.numerify("Model ###")}'
        elif category_name == 'Одежда':
            types = ['футболка', 'джинсы', 'куртка', 'свитер', 'рубашка']
            colors = ['красный(-ая)', 'синий(-ая)', 'зелёный(-ая)', 'чёрный(-ая)', 'белый(-ая)']
            return f'{fake.random_element(colors)} {fake.random_element(types)} {fake.numerify("Размер #XL")}'
        else:
            return fake.product()