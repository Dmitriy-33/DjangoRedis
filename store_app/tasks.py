from celery import shared_task



@shared_task
def add_new_product(product_name: str):
    print(f'Добавлен продукт - {product_name}')