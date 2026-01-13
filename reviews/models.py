from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class Review(models.Model):
    productID = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name = 'reviews',
        verbose_name = 'Товар'
    )
    userID = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name = 'Пользователь'
    )
    rating = models.IntegerField('Рейтинг')
    comment = models.TextField('Отзыв')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Отзыв на {self.product.title}'

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
