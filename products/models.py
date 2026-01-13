from django.db import models



# Create your models here.
class Product(models.Model):
    title = models.CharField('Название', max_length=100)
    description = models.TextField('Описание')
    price = models.IntegerField('Цена')
    category = models.CharField('Категория', max_length=100)
    image = models.TextField('Изображение')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

