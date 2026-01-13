from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['title', 'description', 'price', 'category', 'image']

        labels = {
            'title': 'Название товара',
            'description': 'Описание товара',
            'price': 'Цена товара',
            'category': 'Категория товара',
            'image': 'Изображение товара',
        }